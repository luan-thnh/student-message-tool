from flask import Flask, render_template, request, jsonify, Response
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.options import Options
import json
import os
import time

app = Flask(__name__)

# File để cache dữ liệu
DATA_FILE = 'students_data.json'
CREDENTIALS_FILE = 'credentials.json'

def load_data():
    """Load dữ liệu từ file JSON"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_data(data):
    """Lưu dữ liệu vào file JSON"""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def load_credentials():
    """Load credentials từ file"""
    if os.path.exists(CREDENTIALS_FILE):
        with open(CREDENTIALS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return None

def save_credentials(email, password):
    """Lưu credentials vào file"""
    with open(CREDENTIALS_FILE, 'w', encoding='utf-8') as f:
        json.dump({'email': email, 'password': password}, f)

def create_driver():
    """Tạo Selenium WebDriver"""
    chrome_options = Options()
    chrome_options.add_argument('--headless')
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    chrome_options.add_argument('--disable-gpu')
    chrome_options.add_argument('--window-size=1920,1080')

    driver = webdriver.Chrome(options=chrome_options)
    return driver

def login(driver, email, password):
    """Đăng nhập vào hệ thống"""
    try:
        driver.get('https://qlts.donga.edu.vn/Account/Login')

        # Chờ form load
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, 'Email'))
        )

        # Nhập email và password
        email_input = driver.find_element(By.ID, 'Email')
        password_input = driver.find_element(By.ID, 'Password')

        email_input.clear()
        email_input.send_keys(email)
        password_input.clear()
        password_input.send_keys(password)

        # Submit form
        submit_btn = driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
        submit_btn.click()

        # Chờ redirect sau khi login
        time.sleep(3)

        return True
    except Exception as e:
        print(f"Login error: {str(e)}")
        return False

def get_student_info(driver, phone):
    """Lấy thông tin sinh viên theo số điện thoại"""
    try:
        # Đi đến trang danh sách
        driver.get('https://qlts.donga.edu.vn/tscare/listdt')

        # Chờ table load
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, 'advance14_length'))
        )

        # Select "All" để hiển thị tất cả
        select_element = Select(driver.find_element(By.NAME, 'advance14_length'))
        select_element.select_by_value('-1')

        # Chờ table reload
        time.sleep(3)

        # Tìm row có số điện thoại
        rows = driver.find_elements(By.CSS_SELECTOR, '#advance14 tbody tr')

        for row in rows:
            try:
                cells = row.find_elements(By.TAG_NAME, 'td')
                if len(cells) >= 4:
                    phone_cell = cells[3].text.strip()

                    if phone_cell == phone:
                        # Tìm link chi tiết
                        detail_link = cells[2].find_element(By.TAG_NAME, 'a')
                        detail_url = detail_link.get_attribute('href')

                        # Click vào link
                        driver.get(detail_url)
                        time.sleep(2)

                        # Lấy thông tin từ trang chi tiết
                        # Link TTS
                        link_input = driver.find_element(By.CSS_SELECTOR, 'input[value*="xts.donga.edu.vn/t/"]')
                        link_tts = link_input.get_attribute('value')
                        student_id = link_tts.split('/t/')[-1]

                        # Password - lấy từ text của parent element
                        try:
                            parent = driver.find_element(By.XPATH, '//b[text()="Pass:"]/parent::*')
                            password_text = parent.text
                            # Tách lấy password (phần sau "Pass:")
                            if 'Pass:' in password_text:
                                password = password_text.split('Pass:')[1].strip().split()[0]
                            else:
                                password = ''
                        except:
                            password = ''

                        # Link Zalo
                        zalo_link = ''
                        try:
                            zalo_elem = driver.find_element(By.XPATH, '//b[text()="Linkzalo ngành:"]/following-sibling::a')
                            zalo_link = zalo_elem.get_attribute('href')
                        except:
                            pass

                        # Họ tên
                        name = ''
                        try:
                            # Tìm thẻ b có text "Họ tên:" và lấy text tiếp theo
                            name_element = driver.find_element(By.XPATH, '//b[contains(text(), "Họ tên:")]')
                            parent_element = name_element.find_element(By.XPATH, './parent::*')
                            full_text = parent_element.text
                            # Extract name sau "Họ tên:"
                            if 'Họ tên:' in full_text:
                                name = full_text.split('Họ tên:')[1].strip().split('\n')[0].strip()
                        except:
                            try:
                                # Fallback: thử tìm từ link
                                name_elem = driver.find_element(By.CSS_SELECTOR, 'a[href*="ts_info"]')
                                name = name_elem.text.strip()
                            except:
                                name = ''

                        return {
                            'phone': phone,
                            'name': name,
                            'student_id': student_id,
                            'password': password,
                            'link_tts': link_tts,
                            'zalo_link': zalo_link,
                            'found': True
                        }
            except Exception as e:
                continue

        return {'found': False, 'message': 'Không tìm thấy số điện thoại'}

    except Exception as e:
        print(f"Get student info error: {str(e)}")
        return {'found': False, 'message': f'Lỗi: {str(e)}'}

def sync_all_students_with_progress(driver):
    """Lấy tất cả thông tin sinh viên - stream progress"""
    try:
        driver.get('https://qlts.donga.edu.vn/tscare/listdt')

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, 'advance14_length'))
        )

        # Select "All"
        select_element = Select(driver.find_element(By.NAME, 'advance14_length'))
        select_element.select_by_value('-1')
        time.sleep(3)

        # Load dữ liệu hiện tại
        students_data = load_data()
        total_processed = 0
        total_success = 0

        # Lấy danh sách các link chi tiết
        rows = driver.find_elements(By.CSS_SELECTOR, '#advance14 tbody tr')
        detail_links = []

        for row in rows:
            try:
                cells = row.find_elements(By.TAG_NAME, 'td')
                if len(cells) >= 4:
                    phone = cells[3].text.strip()
                    detail_link = cells[2].find_element(By.TAG_NAME, 'a').get_attribute('href')
                    detail_links.append((phone, detail_link))
            except:
                continue

        total = len(detail_links)
        yield f"data: {json.dumps({'type': 'init', 'total': total})}\n\n"

        # Duyệt qua từng link để lấy chi tiết
        for idx, (phone, detail_url) in enumerate(detail_links, 1):
            try:
                total_processed += 1

                # Kiểm tra xem phone đã có trong cache chưa
                if phone in students_data:
                    # Skip nếu đã có data
                    yield f"data: {json.dumps({'type': 'progress', 'current': idx, 'total': total, 'phone': phone, 'status': 'skipped'})}\n\n"
                    total_success += 1
                    continue

                yield f"data: {json.dumps({'type': 'progress', 'current': idx, 'total': total, 'phone': phone, 'status': 'processing'})}\n\n"

                driver.get(detail_url)
                time.sleep(1)

                # Lấy thông tin
                link_input = driver.find_element(By.CSS_SELECTOR, 'input[value*="xts.donga.edu.vn/t/"]')
                link_tts = link_input.get_attribute('value')
                student_id = link_tts.split('/t/')[-1]

                # Password
                try:
                    parent = driver.find_element(By.XPATH, '//b[text()="Pass:"]/parent::*')
                    password_text = parent.text
                    if 'Pass:' in password_text:
                        password = password_text.split('Pass:')[1].strip().split()[0]
                    else:
                        password = ''
                except:
                    password = ''

                # Link Zalo
                zalo_link = ''
                try:
                    zalo_elem = driver.find_element(By.XPATH, '//b[text()="Linkzalo ngành:"]/following-sibling::a')
                    zalo_link = zalo_elem.get_attribute('href')
                except:
                    pass

                # Họ tên
                name = ''
                try:
                    # Tìm thẻ b có text "Họ tên:" và lấy text tiếp theo
                    name_element = driver.find_element(By.XPATH, '//b[contains(text(), "Họ tên:")]')
                    parent_element = name_element.find_element(By.XPATH, './parent::*')
                    full_text = parent_element.text
                    # Extract name sau "Họ tên:"
                    if 'Họ tên:' in full_text:
                        name = full_text.split('Họ tên:')[1].strip().split('\n')[0].strip()
                except:
                    try:
                        # Fallback: thử tìm từ link
                        name_elem = driver.find_element(By.CSS_SELECTOR, 'a[href*="ts_info"]')
                        name = name_elem.text.strip()
                    except:
                        name = ''

                # Lưu vào dict
                students_data[phone] = {
                    'phone': phone,
                    'name': name,
                    'student_id': student_id,
                    'password': password,
                    'link_tts': link_tts,
                    'zalo_link': zalo_link
                }

                # Lưu vào file ngay lập tức
                save_data(students_data)
                total_success += 1

                yield f"data: {json.dumps({'type': 'progress', 'current': idx, 'total': total, 'phone': phone, 'status': 'success'})}\n\n"

            except Exception as e:
                yield f"data: {json.dumps({'type': 'progress', 'current': idx, 'total': total, 'phone': phone, 'status': 'error', 'error': str(e)})}\n\n"
                continue

        yield f"data: {json.dumps({'type': 'complete', 'total': total_success, 'processed': total_processed})}\n\n"

    except Exception as e:
        yield f"data: {json.dumps({'type': 'error', 'message': str(e)})}\n\n"


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/save-credentials', methods=['POST'])
def save_creds():
    """Lưu thông tin đăng nhập"""
    data = request.json
    email = data.get('email')
    password = data.get('password')

    if email and password:
        save_credentials(email, password)
        return jsonify({'success': True})

    return jsonify({'success': False, 'message': 'Email và password không được để trống'})

@app.route('/api/search', methods=['POST'])
def search_student():
    """Tìm kiếm sinh viên theo số điện thoại"""
    data = request.json
    phone = data.get('phone', '').strip()

    if not phone:
        return jsonify({'success': False, 'message': 'Vui lòng nhập số điện thoại'})

    # Kiểm tra trong cache trước
    cached_data = load_data()
    if phone in cached_data:
        return jsonify({'success': True, 'data': cached_data[phone], 'from_cache': True})

    # Nếu không có trong cache, dùng Selenium
    credentials = load_credentials()
    if not credentials:
        return jsonify({'success': False, 'message': 'Vui lòng cấu hình thông tin đăng nhập trước'})

    driver = None
    try:
        driver = create_driver()

        # Đăng nhập
        if not login(driver, credentials['email'], credentials['password']):
            return jsonify({'success': False, 'message': 'Đăng nhập thất bại'})

        # Lấy thông tin
        result = get_student_info(driver, phone)

        if result.get('found'):
            # Lưu vào cache
            cached_data[phone] = result
            save_data(cached_data)

            return jsonify({'success': True, 'data': result, 'from_cache': False})
        else:
            return jsonify({'success': False, 'message': result.get('message', 'Không tìm thấy')})

    except Exception as e:
        return jsonify({'success': False, 'message': f'Lỗi: {str(e)}'})
    finally:
        if driver:
            driver.quit()

@app.route('/api/sync-all-stream')
def sync_all_stream():
    """Sync tất cả dữ liệu với progress stream"""
    credentials = load_credentials()
    if not credentials:
        def error_gen():
            yield f"data: {json.dumps({'type': 'error', 'message': 'Vui lòng cấu hình thông tin đăng nhập trước'})}\n\n"
        return Response(error_gen(), mimetype='text/event-stream')

    def generate():
        driver = None
        try:
            driver = create_driver()

            # Đăng nhập
            if not login(driver, credentials['email'], credentials['password']):
                yield f"data: {json.dumps({'type': 'error', 'message': 'Đăng nhập thất bại'})}\n\n"
                return

            # Stream progress
            for data in sync_all_students_with_progress(driver):
                yield data

        except Exception as e:
            yield f"data: {json.dumps({'type': 'error', 'message': str(e)})}\n\n"
        finally:
            if driver:
                driver.quit()

    return Response(generate(), mimetype='text/event-stream')

@app.route('/api/sync-all', methods=['POST'])
def sync_all():
    """Sync tất cả dữ liệu"""
    credentials = load_credentials()
    if not credentials:
        return jsonify({'success': False, 'message': 'Vui lòng cấu hình thông tin đăng nhập trước'})

    driver = None
    try:
        driver = create_driver()

        # Đăng nhập
        if not login(driver, credentials['email'], credentials['password']):
            return jsonify({'success': False, 'message': 'Đăng nhập thất bại'})

        # Sync tất cả
        result = sync_all_students(driver)

        return jsonify(result)

    except Exception as e:
        return jsonify({'success': False, 'message': f'Lỗi: {str(e)}'})
    finally:
        if driver:
            driver.quit()

@app.route('/api/get-credentials', methods=['GET'])
def get_creds():
    """Lấy thông tin đăng nhập đã lưu"""
    creds = load_credentials()
    if creds:
        return jsonify({'success': True, 'credentials': creds})
    return jsonify({'success': False})

@app.route('/api/get-students-list', methods=['GET'])
def get_students_list():
    """Lấy danh sách tất cả sinh viên từ cache"""
    try:
        students_data = load_data()
        # Convert dict to list
        students_list = list(students_data.values())
        return jsonify({'success': True, 'students': students_list})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/api/import-json', methods=['POST'])
def import_json():
    """Import dữ liệu từ JSON hoặc parsed HTML"""
    try:
        data = request.json
        students = data.get('data', [])

        if not students:
            return jsonify({'success': False, 'message': 'Không có dữ liệu để import'})

        # Load data hiện tại
        current_data = load_data()

        # Merge data - nếu là list thì convert sang dict với phone làm key
        if isinstance(students, list):
            for student in students:
                phone = student.get('phone')
                if phone:
                    # Merge với data cũ nếu có
                    if phone in current_data:
                        current_data[phone].update(student)
                    else:
                        current_data[phone] = student
        elif isinstance(students, dict):
            # Nếu là dict thì merge trực tiếp
            current_data.update(students)

        # Save
        save_data(current_data)

        return jsonify({'success': True, 'count': len(students) if isinstance(students, list) else len(students.keys())})

    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

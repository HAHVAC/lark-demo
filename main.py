import requests
import json

# --- CẤU HÌNH (Thay thông tin của bạn vào đây) ---
APP_ID = "cli_a86c8d95bb38502f"       # Thay bằng App ID của bạn
APP_SECRET = "IlFcgqebO12xY5AIACJs1gQoEPMTF6lK"   # Thay bằng App Secret của bạn
BASE_ID = "QbYjbY2tlajqJdsSoIslzBMKgHd"      # Thay bằng App Token (Base ID)
TABLE_ID = "tblFOi9CIUruqefz"          # Thay bằng Table ID

def get_lark_token():
    """Bước 1: Lấy Tenant Access Token (Giống như chìa khóa vào nhà)"""
    url = "https://open.larksuite.com/open-apis/auth/v3/tenant_access_token/internal"
    headers = {"Content-Type": "application/json; charset=utf-8"}
    payload = {
        "app_id": APP_ID,
        "app_secret": APP_SECRET
    }
    
    response = requests.post(url, headers=headers, json=payload)
    if response.status_code == 200:
        return response.json().get("tenant_access_token")
    else:
        print(f"Lỗi lấy Token: {response.text}")
        return None

def get_base_records(token):
    """Bước 2: Dùng Token để lấy dữ liệu từ Base"""
    url = f"https://open.larksuite.com/open-apis/bitable/v1/apps/{BASE_ID}/tables/{TABLE_ID}/records"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    # Lấy thử 10 bản ghi đầu tiên
    params = {"page_size": 10} 
    
    response = requests.get(url, headers=headers, params=params)
    if response.status_code == 200:
        data = response.json()
        items = data.get("data", {}).get("items", [])
        return items
    else:
        print(f"Lỗi lấy dữ liệu: {response.text}")
        return []

def main():
    print("🚀 Đang kết nối tới Lark Base...")
    
    # 1. Lấy Token
    token = get_lark_token()
    if not token:
        return

    # 2. Lấy dữ liệu
    records = get_base_records(token)
    
    # 3. Hiển thị kết quả
    print(f"✅ Đã tìm thấy {len(records)} bản ghi:")
    for record in records:
        # In ra ID bản ghi và Dữ liệu thô của các trường
        print(f"- Record ID: {record['record_id']}")
        print(f"  Fields: {json.dumps(record['fields'], ensure_ascii=False)}")
        print("-" * 20)

if __name__ == "__main__":
    main()
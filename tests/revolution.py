from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import os

# Devices for responsive testing
devices = {
    "Desktop": {"width": 1920, "height": 1080, "userAgent": None},
    "Tablet": {"width": 768, "height": 1024, "userAgent": "Mozilla/5.0 (iPad; CPU OS 15_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.0 Mobile/15E148 Safari/604.1"},
    "Mobile": {"width": 390, "height": 844, "userAgent": "Mozilla/5.0 (iPhone; CPU iPhone OS 15_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.0 Mobile/15E148 Safari/604.1"}
}

# Side menu items to check
menu_items = [
    "Business Tools", "Service Partner", "Customer Review",
    "Partner Analysis", "Shop Overview", "System Dashboard",
    "Server Health", "Error Logs", "Performance",
    "User Management", "Eastri Management", "Coupon Management"
]

# Directory to save screenshots
screenshot_dir = "screenshots"
os.makedirs(screenshot_dir, exist_ok=True)

def create_driver(device_info):
    options = webdriver.ChromeOptions()
    if device_info["userAgent"]:
        mobile_emulation = {
            "deviceMetrics": {"width": device_info["width"], "height": device_info["height"], "pixelRatio": 3.0},
            "userAgent": device_info["userAgent"]
        }
        options.add_experimental_option("mobileEmulation", mobile_emulation)
    else:
        options.add_argument(f"--window-size={device_info['width']},{device_info['height']}")
    service = Service(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=options)

try:
    for device_name, device_info in devices.items():
        print(f"\n🔹 Testing on {device_name} view...")
        driver = create_driver(device_info)
        driver.get("http://localhost:3000/")
        time.sleep(3)

        # Check each menu item
        for item in menu_items:
            try:
                element = driver.find_element(By.XPATH, f"//p[contains(text(), '{item}')] | //a[contains(text(), '{item}')]")
                print(f"✅ '{item}' found! Text: {element.text}")
            except:
                print(f"❌ '{item}' NOT found!")

        # Take screenshot for this device
        screenshot_path = os.path.join(screenshot_dir, f"{device_name}.png")
        driver.save_screenshot(screenshot_path)
        print(f"📸 Screenshot saved: {screenshot_path}")

        driver.quit()

finally:
    print("\nAll responsive checks completed.")

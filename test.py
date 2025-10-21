from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

driver.get("http://127.0.0.1:8000/")
time.sleep(2)

contact_us_link = driver.find_element(By.LINK_TEXT, 'Contact Us')
contact_us_link.click()
time.sleep(2)

name_field = driver.find_element(By.ID, 'name')
name_field.send_keys("sakhawat")

email_field = driver.find_element(By.ID, 'email')
email_field.send_keys("sakhawat@gmail.com")

message_field = driver.find_element(By.ID, 'message')
message_field.send_keys("This is a test message.")

submit_button = driver.find_element(By.CLASS_NAME, 'btn')
submit_button.click()
time.sleep(2)

sign_in_button = driver.find_element(By.LINK_TEXT, 'Sign in')
sign_in_button.click()
time.sleep(2)

# Fill the Sign Up form
email_input = driver.find_element(By.ID, 'email')
email_input.send_keys("sakhawat@gmail.com")

password_input = driver.find_element(By.ID, 'pwd')
password_input.send_keys("22201077")

# Click on the 'Log in' button
login_button = driver.find_element(By.CLASS_NAME, 'btn')
login_button.click()
time.sleep(2)

driver.get("http://127.0.0.1:8000/inventory/stockIn/")

sku_field = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, 'sku'))
)
sku_field.send_keys("123456")

name_field = driver.find_element(By.NAME, 'name')
name_field.send_keys("Test Product")

warehouse_field = driver.find_element(By.NAME, 'warehouse')
warehouse_field.send_keys("Main Warehouse")

quantity_field = driver.find_element(By.NAME, 'quantity')
quantity_field.send_keys("100")

cost_field = driver.find_element(By.NAME, 'unit_cost')
cost_field.send_keys("25.50")

# Find and click the 'Post Receipt' button
post_receipt_button = driver.find_element(By.CLASS_NAME, 'btn.primary')
post_receipt_button.click()

time.sleep(2)

driver.get("http://127.0.0.1:8000/inventory/stockOut/")

time.sleep(2)

sku_field = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, 'stock_in'))  # Use the correct name attribute
)
sku_field.send_keys("SKU123456")

# Fill in the "Quantity" input field with dummy data
quantity_field = driver.find_element(By.NAME, 'quantity')  # Use the correct name attribute
quantity_field.send_keys("20")

# Fill in the "Warehouse" input field with dummy data
warehouse_field = driver.find_element(By.NAME, 'warehouse')  # Use the correct name attribute
warehouse_field.send_keys("Main Warehouse")

# Fill in the "Reason / Ref" input field with dummy data
reason_field = driver.find_element(By.NAME, 'reason')  # Use the correct name attribute
reason_field.send_keys("Damaged Goods")

# Locate and click the "Post Issue" button to submit the form
post_issue_button = driver.find_element(By.CLASS_NAME, 'btn.primary')
post_issue_button.click()

time.sleep(2)  # Optional: Wait for the form submission to complete or page to reload


driver.get("http://127.0.0.1:8000/products/updateProduct/")

time.sleep(2)

sku_field = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, 'sku'))
)
sku_field.send_keys("SKU123456")

# Fill in the "Name" input field with dummy data
name_field = driver.find_element(By.NAME, 'name')
name_field.send_keys("Test Product")

# Fill in the "On-Hand Qty" input field with dummy data
on_hand_field = driver.find_element(By.NAME, 'on_hand')
on_hand_field.send_keys("50")

# Fill in the "Unit Price" input field with dummy data
unit_price_field = driver.find_element(By.NAME, 'unit_price')
unit_price_field.send_keys("20.99")

# Locate and click the "Save / Update" button to submit the form
save_update_button = driver.find_element(By.CLASS_NAME, 'btn.primary')
save_update_button.click()

time.sleep(2)  # Optional: Wait for the form submission to complete or page to reload

driver.get("http://127.0.0.1:8000/products/productsList/")

time.sleep(2) 

driver.get("http://127.0.0.1:8000/footer/support/")


time.sleep(2) 

message_field = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, 'message'))  # Adjust locator if necessary
)
message_field.send_keys("This is a test message for the features page.")

# Locate and click the "Send Message" button
send_message_button = driver.find_element(By.CLASS_NAME, 'btn')  # Adjust the class name if necessary
send_message_button.click()

time.sleep(2)  # Optional: Wait for the message to be sent or page to update

driver.quit()

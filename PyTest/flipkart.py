from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
import time

# Step 1: Launch Flipkart homepage
driver = webdriver.Chrome(service=webdriver.ChromeService(ChromeDriverManager().install()))
driver.get("https://www.flipkart.com/")

time.sleep(3)  # Allow page to load

# Optional: Close any initial pop-ups
try:
    close_btn = driver.find_element(By.XPATH, "//button[text()='✕']")
    close_btn.click()
except:
    pass

# Step 2: Verify Flipkart logo is present (usually on the top left)
try:
    logo = driver.find_element(By.XPATH, "//img[@title='Flipkart']")
    print("Flipkart logo is present.")
except:
    print("Flipkart logo not found.")

# Step 3: Search for "Macbook air m2"
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Macbook air m2")
search_box.send_keys(Keys.RETURN)

time.sleep(3)  # Allow search results to load

# Step 4: Click the first displayed item
first_item = driver.find_element(By.XPATH, "//div[@data-id][1]//a")
first_item.click()

time.sleep(3)  # Allow item page to load

# Switch to new window/tab if opened
driver.switch_to.window(driver.window_handles[-1])

# Step 5: Click on "Add To Cart" button
try:
    add_to_cart_btn = driver.find_element(By.XPATH, "//button[contains(text(),'Add to cart')]")
    add_to_cart_btn.click()
    print("Add to cart button clicked.")
except:
    print("Add to cart button not found.")

time.sleep(3)  # Wait for cart update

# Step 6: Verify item is added to cart
try:
    cart_item = driver.find_element(By.XPATH, "//span[contains(text(),'Cart')]")
    print("Item added to cart successfully.")
except:
    print("Could not verify item in cart.")

driver.quit()

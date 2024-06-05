import os, math, time
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import selenium.common.exceptions
import pandas as pd
import scraper.utils as utils
from scraper.utils import Debug_Logger

info_logger = Debug_Logger('Scraper_modules', 20, 'INFO.log')
debug_logger = Debug_Logger('Scraper_modules', 10, 'DEBUG.log')

def get_data():
    global driver
    info_logger.log('Get reports from web.')
    id = None
    publish_date = None
    title = None
    tag = None
    content = None
    
    try:
        tag_class = 'view-content'
        
        articles = driver.find_elements(By.CLASS_NAME, tag_class)
        for article in articles:
            article.click()

            id = driver.find_element(By.CLASS_NAME, 'entity-list-repno').text
            print(id)
            
            tag = driver.find_element(By.ID, 'kanban').get_attribute('class')
            print(tag)

            title = driver.find_element(By.CLASS_NAME, 'title').text
            # utils.webname_filter.sub('', driver.title)
            print(title)

            publish_date =  driver.find_element(By.CLASS_NAME, 'entity-list-date').text
            print(publish_date)

        next_page()
    except:
        debug_logger.log('', 30)
        raise

def next_page():
    pager_tag = 'pager-next'
    driver.back()
    next_page = driver.find_element(By.CLASS_NAME, pager_tag)
    next_page.click()

def scrolling(counter, web):
    info_logger.log('Scrolling...')

    global driver
    element = driver.find_element(By.CLASS_NAME, 'bds-c-modal__content-window')
    review_block = driver.find_element(By.CLASS_NAME, 'info-reviews-block')
    size = element.size
    w = size['width'] 
    h = size['height']

    #Calculate where to click
    click_place_x = math.floor(w / 2)-1
    click_place_y = math.floor(h / 2)-20

    last_h = review_block.size['height']
    current_h = 0
    while True:
        try:
            ActionChains(driver).move_to_element(element)\
                .move_by_offset(click_place_x, click_place_y)\
                .click().perform()
            time.sleep(0.02)
            current_h = review_block.size['height']
            if current_h <= last_h:
                info_logger.log('Scrolled to bottom')
                return
        except selenium.common.exceptions.StaleElementReferenceException as sere:
            time.sleep(2)
            debug_logger.log((sere, sere.args), 30)
            continue
        except selenium.common.exceptions.TimeoutException as te:
            debug_logger.log((te, te.args), 30)
            continue
        except:
            raise

def write_to_xlsx(data, filename, format):
    '''Write reviews into formatted file

    data: list of reviews
    filename: web title
    dir: parameter from get_review, default: 'SaveData'
    format: 'csv' or 'json'
    '''
    # save file into this directory
    filepath = filename + '.' + format
    info_logger.log(f'Write to {filepath}...')
    cols = ['time','rating', 'comment']
    df = pd.DataFrame(data, columns=cols) # this insert the head
    # df = pd.DataFrame(data) # headless column name
    if format == 'csv':
        df.to_csv(filepath, encoding='utf-8', index=False, header=None)
    
    if format == 'json':
        df.to_json(filepath, orient='records', indent=4, force_ascii=False)
    
    return filepath

def get_reports(url: str = None,
                save_path: str = 'SaveData',
                format: str = 'json'):
    '''
    Get reviews on Googlemap or Foodpanda
    * url: website url at "Overview Tab"
    * webname: It is set by selecting platform
    * save_path: Where the data will be saved
    * format: Filename extension(filename suffix) of saved data
    Returns the path of saved file
    >>> ex: 'SaveData\虎尾小籠包(虎尾站)-Google地圖\虎尾小籠包(虎尾站)-Google地圖.json'
    '''

    if url is None:
        raise Exception('url is None, string is required')
    elif type(url) is not str:
        raise Exception('url must be a string')

    if format not in ['csv', 'json']:
        raise Exception('format must be csv or json')

    try:
        # setup webdriver options
        options = webdriver.ChromeOptions()
        options.add_argument('--no-sandbox')
        options.add_argument("--head")  # show browser or not
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        options.add_argument("--lang=en-US")
        # options.add_experimental_option('prefs', {'intl.accept_languages': 'en,en_US',
        #                                           'profile.managed_default_content_settings.images': 2})
        options.add_argument("--disable-blink-features")
        options.add_argument("--disable-blink-features=AutomationControlled")
        # options.add_extension('.\\Data_local\\Mouse-Coordinates.crx')
        # ua = UserAgent()
        # user_agent = ua.random
        # options.add_argument(f'--user-agent={user_agent}')
        global driver
        driver = webdriver.Chrome(options=options)
        # get web from the url
        driver.get(url) # uncomment this line
        
        # wait for web is properly loaded
        try:
            wait = WebDriverWait(driver, timeout=2)
            wait.until(lambda d : driver.is_displayed())
        except:
            pass
        
        # format the web title for further use
        webTitle = utils.webname_filter.sub('', driver.title)
        get_data()
        return webTitle
        
    # TODO: catch more exceptions
    except:
        # print('Failed to scrape web')
        raise
    finally:
        driver.close()
        driver.quit()
        # os.system("taskkill /f /im chrome.exe")

if __name__ == '__main__':
    get_reports()
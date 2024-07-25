import re
import logging

invalid_chars = '<>:"/\|?*｜\n. '
invalid_char_pattern = '|'.join(map(re.escape, invalid_chars))
webname_filter = re.compile(invalid_char_pattern)
'''re object with pattern: '<>:"/\|?*｜\\n .\''''

url_regex = re.compile(r"^(?P<protocol>[a-z\-]+)?:?(?P<slash>\/\/)?(?P<host>[a-zA-Z0-9\./]+)?(?P<port>:\d+)?$")
'''re object with pattern to filter url'''

en_str_regex = re.compile(r'[a-zA-Z0-9_.:/-]+')
'''re object with pattern to filter english string'''

lineid_regex = re.compile(r'[a-zA-Z0-9@_.-]+')
'''re object with pattern to filter english string'''

# TODO: Add function documentation
def parse_url(text: str):
    '''Parse url from string
    
    '''

    urls = []
    text = sep_english(text)
    words = text.split()
    
    for part in words:
        match = url_regex.match(part)
        if match and match.group('protocol') and match.group('host'):
            # print(f"protocol {match.group('protocol')}")  # Outputs: http
            # print(f"host {match.group('host')}")  # Outputs: example.com
            # print(f"port {match.group('port')}")  # Outputs: :80
            urls.append(part)
    
    return urls

def parse_lineid(input_string: str):
    '''Parse Line ID from string
    
    '''

    words  = lineid_regex.findall(input_string)

    for line_id in words:
        input_string = input_string.replace(line_id, f' {line_id} ', 1)

    return input_string.split()

def sep_english(input_string: str):
    '''Apped head and end with spaces to english string'''
    # Use regular expression to find English words and URLs
    english_words = en_str_regex.findall(input_string)

    # Add space before and after each English word
    for word in english_words:
        input_string = input_string.replace(word, f' {word} ', 1)

    return input_string

class Debug_Logger:
    '''Custom logger class'''

    def __init__(self, logger_name, log_level=logging.DEBUG, filename='debug.log'):
        '''
        logger_name: name of logger
        log_level: logging level
            CRITICAL: 50
            ERROR: 40
            WARNING: 30
            INFO: 20
            DEBUG: 10
        filename: name of log file
        '''
        self.logger = logging.getLogger(logger_name)
        self.logger.setLevel(log_level)
        self._setup_console_handler()
        self._setup_file_handler(filename)

    def _setup_console_handler(self):
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.DEBUG)
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        console_handler.setFormatter(formatter)
        self.logger.addHandler(console_handler)

    def _setup_file_handler(self, filename):
        file_handler = logging.FileHandler(filename, encoding='utf-8')
        file_handler.setLevel(logging.DEBUG)
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)
        self.logger.addHandler(file_handler)

    def log(self, message, level=logging.INFO):
        '''
        level:
            CRITICAL: 50
            ERROR: 40
            WARNING: 30
            INFO: 20
            DEBUG: 10
        '''
        self.logger.log(level, message)
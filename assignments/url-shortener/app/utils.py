# TODO: Implement utility functions here
# Consider functions for:
# - Generating short codes
# - Validating URLs
# - Any other helper functions you need

import re
import random
import string

def is_valid_url(url):
    regex = re.compile(
        r'^(https?:\/\/)?'  # optional http or https
        r'[\w\-]+(\.[\w\-]+)+[/#?]?.*$',  # domain and optional path
        re.IGNORECASE
    )
    return re.match(regex, url) is not None

def generate_short_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

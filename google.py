#!/usr/bin/python3

import sys
import urllib.parse
import webbrowser

def url_encode(sentence):
    return urllib.parse.quote_plus(sentence)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python script.py <sentence>")
        sys.exit(1)

    # Join all arguments into a single string, separated by spaces
    sentence = " ".join(sys.argv[1:])
    encoded_sentence = url_encode(sentence)
    query_url = f"https://www.google.com/search?q={encoded_sentence}"
    webbrowser.open(query_url, new=0, autoraise=True)

# hdhr2xml
Python Script downloads guide data using the HDHomeRun API

1. Download the script. This will try to find your HDHR using mDNS, but if it fails be sure to change the IP Address on line 40 to the IP address of your HDHomeRun.
2. On a computer with Python3 run: python3 hdhr2xml.py
3. If successful, the guide.xml will appear in the same directory. You can use this file in Jellyfin, TVHeadend, Threadfin, or whatever other system you're using. 


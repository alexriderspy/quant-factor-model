"""Download free daily returns from the Kenneth R. French Data Library (Dartmouth): industries, five factors, and momentum."""
import io
import urllib.request
import zipfile

SITE = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/"
FILES = ["49_Industry_Portfolios_daily_CSV.zip", "F-F_Research_Data_5_Factors_2x3_daily_CSV.zip", "F-F_Momentum_Factor_daily_CSV.zip"]

if __name__ == "__main__":
    for name in FILES:
        request = urllib.request.Request(SITE + name, headers={"User-Agent": "Mozilla/5.0"})
        zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(request).read())).extractall("data")
        print("saved", name)

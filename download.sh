#!/bin/bash
# Download the entire data for the project
# (hosted on Zenodo). This allows large data
# files to be downloaded without hosting too
# much on the GitHub repo

mkdir _tmp
cd _tmp
# Downloading main data
wget https://zenodo.org/records/17536234/files/2025-quests-compression-data.tar.gz

tar -zxf 2025-quests-compression-data.tar.gz
rm README.md

cd ..
mv _tmp/data .
mv _tmp/data_csv .
rm _tmp/2025-quests-compression-data.tar.gz
rmdir _tmp

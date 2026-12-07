# Teraget

Teraget is a download tool that searches for all the links on the webpage and downloads them. 
You can specify the file extension you wish to search the website for, for example, pdf files.

## Installation
To install teraget you have to [have pip installed](https://pip.pypa.io/en/stable/installation/)


Once pip is installed, you can install terget with `pipx install teraget`

## Usage

To get to the help menu, run `teraget --help`
This will show you the available options and how to use the teraget command. Basic usage and a description of each option is below as well.

To use teraget, run `teraget <url>`
This will download all the file links on the webpage to the current working directory.

arguments | description
--------- | -----------
--help | Show the help menu
--file-extension | The file extension to search for. If this is left blank, it will download all links in the website.
--output-dir | The directory to save the files to. If this is left blank, it will save the files to the current working directory.
--allow-duplicates | Allow duplicates to be downloaded. If this is set to false, duplicates will be skipped. Currently does nothing.
--max-depth | The maximum depth to scan for files. This is set to 1 by default.
--format | The format to save the files to. If this is left blank, links will be saved as the file extension of the link or as a .html file if the link is a website.
--streaming | Stream the file in chunks, instead of saving it all at once. This is set to true by default. You can set it to false if the file is small.



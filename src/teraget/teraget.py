import requests
from bs4 import BeautifulSoup
import typer
from typing_extensions import Annotated
import os
from rich import print

def teraget(
    url: Annotated[str, typer.Argument(help="The URL of the websites to scan for PDFs and download them")],
    file_extension: Annotated[str, typer.Option(help="The file extension that will be downloaded. If this is left blank, it will download all links in the website.")] = "",
    output_dir: Annotated[str, typer.Option(help="The directory to save the PDFs to")] = "./",
    allow_duplicates: Annotated[bool, typer.Option(help="Allow duplicates to be downloaded")] = True,
    max_depth: Annotated[int, typer.Option(help="The maximum depth to scan for PDFs")] = 1,
    format: Annotated[str, typer.Option(help="The format to save the files to. If this is left blank, links will be saved as the file extension of the link or as a .html file if the link is a website.")] = "",
    streaming: Annotated[bool, typer.Option(help="Stream the file in chunks, instead of saving it all at once. This is set to true by default. You can set it to false if the file is small.")] = True,
):
    total_depth = 0
    download_pdfs(url, output_dir, allow_duplicates, max_depth, total_depth, file_extension, format, streaming)

def download_pdfs(url: str, output_dir: str, allow_duplicates: bool, max_depth: int, total_depth: int, file_extension: str, format: str, streaming: bool):
    if total_depth >= max_depth:
        return

    total_depth += 1

    read = requests.get(url)

    html_content = read.content

    soup = BeautifulSoup(html_content, "html.parser")
    listoflinks = get_page_links(soup)

    if file_extension != "":
        download_links = [link for link in listoflinks if link.get("href").endswith("." + file_extension)]
    else:
        download_links = listoflinks

    for link in download_links:
        download_url = link["href"]
        download_link(download_url, output_dir, format, streaming)

    for link in listoflinks:
        if link.get("href"):
            download_pdfs(link.get("href"), output_dir, allow_duplicates, max_depth, total_depth, file_extension, format, streaming)

def get_page_links(soup):
    return [link for link in soup.find_all("a", attrs={"href": True}) if link.get("href").startswith("http")]

def download_link(link: str, output_dir: str, format: str, streaming: bool):
    response = requests.get(link, stream=streaming)
    if response.status_code == 200:
        if streaming:
            with open(os.path.join(output_dir, get_file_name(link, format)), "wb") as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
        else:
            with open(os.path.join(output_dir, get_file_name(link, format)), "wb") as f:
                f.write(response.content)
        print(f"[bold green]Downloaded {link}[/bold green]")
    else:
        print(f"[bold red]Failed to download {link}[/bold red]. Status code: {response.status_code}. Reason: {response.reason}")

def get_file_name(link: str, format: str):
    if format == "":
        return link.split("/")[-1]
    else:
        return link.split("/")[-1].split(".")[0] + "." + format

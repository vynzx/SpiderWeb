import click, requests, colorama
from bs4 import BeautifulSoup as b
from urllib.parse import urljoin
from collections import deque

@click.command()
@click.argument("target")
@click.option(
    "--timeout",
    default=10,
    type=int,
    help="HTTP Timeout in seconds (default: 10)"
)
def crawl(target, timeout):
    click.echo(colorama.Fore.GREEN + fr"""
  ________  ________  ___  ________  _______   ________  ___       __   _______   ________
|\   ____\|\   __  \|\  \|\   ___ \|\  ___ \ |\   __  \|\  \     |\  \|\  ___ \ |\   __  \
\ \  \___|\ \  \|\  \ \  \ \  \_|\ \ \   __/|\ \  \|\  \ \  \    \ \  \ \   __/|\ \  \|\ /_
 \ \_____  \ \   ____\ \  \ \  \ \\ \ \ \_|/_\ \   _  _\ \  \  __\ \  \ \  \_|/_\ \   __  \
  \|____|\  \ \  \___|\ \  \ \  \_\\ \ \  \_|\ \  \\  \\ \  \|\__\_\  \ \  \_|\ \ \  \|\  \
    ____\_\  \ \__\    \ \__\ \_______\ \_______\ \__\\ _\\ \____________\ \_______\ \_______\
   |\_________\|__|     \|__|\|_______|\|_______|\|__|\|__|\|____________|\|_______|
   \|_________|

 - Base link: {target}
 - Timeout: {timeout}

 """)

    queue = deque([target])
    visited = set()

    while queue:
        url = queue.popleft()

        if url in visited:
            continue

        visited.add(url)

        try:
            page = requests.get(url, timeout=timeout)
            page.raise_for_status()

            statut = page.status_code

            print(
                colorama.Fore.GREEN + "[+] Crawling "
                + colorama.Fore.WHITE + url,
                colorama.Fore.YELLOW + f"[STATUS CODE: {statut}]"
            )

            soup = b(page.text, "html.parser")
            links = soup.find_all("a", href=True)

            for link in links:
                new_url = urljoin(url, link["href"])

                if new_url not in queue and new_url not in visited:
                    queue.append(new_url)

        except requests.RequestException as e:
            print(
                colorama.Fore.RED
                + f"[!] Request error on {url}: {e}"
            )
            continue


if __name__ == "__main__":
    crawl()
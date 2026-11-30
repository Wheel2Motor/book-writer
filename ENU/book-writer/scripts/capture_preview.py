"""Save a screenshot of a local HTML page or a page from a local PDF."""

import argparse
import sys
from pathlib import Path


def positive_int(value: str) -> int:
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("Enter an integer greater than zero.")
    return number


def capture_html(source: Path, options: argparse.Namespace) -> bytes:
    try:
        from playwright.sync_api import Error as PlaywrightError
        from playwright.sync_api import sync_playwright
    except ImportError as error:
        raise RuntimeError(
            "HTML screenshots require Playwright. In the project environment, run "
            "python -m pip install playwright and then python -m playwright install chromium."
        ) from error

    with sync_playwright() as playwright:
        try:
            browser = playwright.chromium.launch(channel=options.browser_channel)
        except PlaywrightError as error:
            message = str(error).splitlines()[0]
            raise RuntimeError(
                f"Could not start the browser. {message}\n"
                "Run python -m playwright install chromium or use --browser-channel "
                "to select an installed browser."
            ) from error

        try:
            context = browser.new_context(
                viewport={"width": options.width or 1440, "height": options.height or 1000},
                device_scale_factor=1,
                offline=True,
                accept_downloads=False,
                service_workers="block",
            )
            page = context.new_page()
            timeout = options.timeout_ms or 15000
            page.goto(source.as_uri(), wait_until="load", timeout=timeout)
            page.wait_for_function(
                "() => !document.fonts || document.fonts.status === 'loaded'",
                timeout=timeout,
            )
            return page.screenshot(
                full_page=options.full_page,
                animations="disabled",
                timeout=timeout,
            )
        except PlaywrightError as error:
            raise RuntimeError(f"Could not capture the page. {error}") from error
        finally:
            browser.close()


def capture_pdf(source: Path, options: argparse.Namespace) -> bytes:
    try:
        import pymupdf
    except ImportError as error:
        raise RuntimeError(
            "PDF screenshots require PyMuPDF. In the project environment, run python -m pip install pymupdf."
        ) from error

    with pymupdf.open(str(source)) as document:
        if document.needs_pass:
            raise ValueError("Export the password-protected PDF to a readable local file first.")
        page_number = options.page or 1
        if page_number > document.page_count:
            raise ValueError(f"Requested page {page_number}, but the PDF has {document.page_count} pages.")
        page = document.load_page(page_number - 1)
        return page.get_pixmap(dpi=options.dpi or 144, alpha=False).tobytes("png")


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Save a local HTML or PDF page as a PNG screenshot.")
    parser.add_argument("source", type=Path, help="local .html, .htm, or .pdf file")
    parser.add_argument("output", type=Path, help="path to a new .png file")

    html = parser.add_argument_group("HTML options (load local assets offline)")
    html.add_argument("--width", type=positive_int, help="viewport width in pixels (default: 1440)")
    html.add_argument("--height", type=positive_int, help="viewport height in pixels (default: 1000)")
    html.add_argument("--full-page", action="store_true", help="capture the full page (default: viewport only)")
    html.add_argument("--timeout-ms", type=positive_int, help="timeout per browser operation (default: 15000 ms)")
    html.add_argument("--browser-channel", choices=("chrome", "msedge"), help="use an installed browser")

    pdf = parser.add_argument_group("PDF options")
    pdf.add_argument("--page", type=positive_int, help="one-based page number (default: 1)")
    pdf.add_argument("--dpi", type=positive_int, help="rendering resolution (default: 144 DPI)")

    options = parser.parse_args()
    source = options.source.expanduser().absolute()
    output = options.output.expanduser().absolute()
    source_format = source.suffix.lower()
    if source_format not in {".html", ".htm", ".pdf"} or not source.is_file():
        parser.error(f"Specify a readable local HTML or PDF file: {source}")
    if output.suffix.lower() != ".png" or not output.parent.is_dir():
        parser.error(f"Specify a .png path in an existing directory: {output}")
    if output.exists() or output.is_symlink():
        parser.error(f"The output path already exists. Choose another filename: {output}")

    html_options = (
        options.width,
        options.height,
        options.full_page,
        options.timeout_ms,
        options.browser_channel,
    )
    pdf_options = (options.page, options.dpi)
    if source_format == ".pdf" and any(html_options):
        parser.error("HTML options apply only to HTML files.")
    if source_format != ".pdf" and any(pdf_options):
        parser.error("--page and --dpi apply only to PDF files.")

    try:
        if source_format == ".pdf":
            png = capture_pdf(source, options)
        else:
            png = capture_html(source, options)
        with output.open("xb") as file:
            file.write(png)
    except (OSError, RuntimeError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1

    print(output)
    return 0


if __name__ == "__main__":
    sys.exit(main())

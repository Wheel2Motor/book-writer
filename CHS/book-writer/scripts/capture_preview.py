"""Save a screenshot of a local HTML page or a page from a local PDF."""

import argparse
import sys
from pathlib import Path


def positive_int(value: str) -> int:
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("请输入大于零的整数。")
    return number


def capture_html(source: Path, options: argparse.Namespace) -> bytes:
    try:
        from playwright.sync_api import Error as PlaywrightError
        from playwright.sync_api import sync_playwright
    except ImportError as error:
        raise RuntimeError(
            "截取 HTML 需要 Playwright。请在项目虚拟环境中运行 "
            "python -m pip install playwright，然后运行 "
            "python -m playwright install chromium。"
        ) from error

    with sync_playwright() as playwright:
        try:
            browser = playwright.chromium.launch(channel=options.browser_channel)
        except PlaywrightError as error:
            message = str(error).splitlines()[0]
            raise RuntimeError(
                f"无法启动浏览器。{message}\n"
                "请运行 python -m playwright install chromium，"
                "或通过 --browser-channel 选择已安装的浏览器。"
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
            raise RuntimeError(f"页面截图失败。{error}") from error
        finally:
            browser.close()


def capture_pdf(source: Path, options: argparse.Namespace) -> bytes:
    try:
        import pymupdf
    except ImportError as error:
        raise RuntimeError(
            "截取 PDF 需要 PyMuPDF。请在项目虚拟环境中运行 python -m pip install pymupdf。"
        ) from error

    with pymupdf.open(str(source)) as document:
        if document.needs_pass:
            raise ValueError("需要密码的 PDF 请先转换成可读取的本地预览文件。")
        page_number = options.page or 1
        if page_number > document.page_count:
            raise ValueError(f"请求第 {page_number} 页，但 PDF 只有 {document.page_count} 页。")
        page = document.load_page(page_number - 1)
        return page.get_pixmap(dpi=options.dpi or 144, alpha=False).tobytes("png")


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="将本地 HTML 或 PDF 页面截成 PNG。")
    parser.add_argument("source", type=Path, help="本地 .html、.htm 或 .pdf 文件")
    parser.add_argument("output", type=Path, help="新建的 .png 文件路径")

    html = parser.add_argument_group("HTML 选项（离线加载本地资源）")
    html.add_argument("--width", type=positive_int, help="视口宽度，默认 1440 像素")
    html.add_argument("--height", type=positive_int, help="视口高度，默认 1000 像素")
    html.add_argument("--full-page", action="store_true", help="截取整页，默认截取视口")
    html.add_argument("--timeout-ms", type=positive_int, help="各浏览器操作超时，默认 15000 毫秒")
    html.add_argument("--browser-channel", choices=("chrome", "msedge"), help="使用已安装的浏览器")

    pdf = parser.add_argument_group("PDF 选项")
    pdf.add_argument("--page", type=positive_int, help="从 1 开始的页码，默认第 1 页")
    pdf.add_argument("--dpi", type=positive_int, help="渲染分辨率，默认 144 DPI")

    options = parser.parse_args()
    source = options.source.expanduser().absolute()
    output = options.output.expanduser().absolute()
    source_format = source.suffix.lower()
    if source_format not in {".html", ".htm", ".pdf"} or not source.is_file():
        parser.error(f"请输入可读取的本地 HTML 或 PDF 文件。{source}")
    if output.suffix.lower() != ".png" or not output.parent.is_dir():
        parser.error(f"请指定现有目录中的 .png 路径。{output}")
    if output.exists() or output.is_symlink():
        parser.error(f"输出路径已存在，请另选文件名。{output}")

    html_options = (
        options.width,
        options.height,
        options.full_page,
        options.timeout_ms,
        options.browser_channel,
    )
    pdf_options = (options.page, options.dpi)
    if source_format == ".pdf" and any(html_options):
        parser.error("HTML 选项仅适用于 HTML 文件。")
    if source_format != ".pdf" and any(pdf_options):
        parser.error("--page 和 --dpi 仅适用于 PDF 文件。")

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

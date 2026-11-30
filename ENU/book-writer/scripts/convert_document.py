#!/usr/bin/env python3
"""Convert local writing files with Pandoc."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


FORMATS = {
    ".md": "markdown",
    ".markdown": "markdown",
    ".org": "org",
    ".rst": "rst",
    ".typ": "typst",
    ".typst": "typst",
    ".tex": "latex",
    ".latex": "latex",
    ".html": "html",
    ".htm": "html",
    ".docx": "docx",
    ".odt": "odt",
    ".epub": "epub",
    ".ipynb": "ipynb",
}


def find_pandoc(executable):
    path = shutil.which(os.path.expanduser(executable) if executable else "pandoc")
    if path:
        return str(Path(path).resolve())
    if executable:
        raise ValueError(f"Pandoc executable not found: {executable}")

    try:
        from pypandoc import get_pandoc_path

        path = get_pandoc_path()
    except (ImportError, OSError):
        raise ValueError(
            "Pandoc is unavailable. Install it, use --pandoc PATH, or run "
            "this script with `uv run --no-project --with pypandoc-binary python`."
        ) from None
    return str(Path(path).resolve())


def convert(args):
    inputs = [path.expanduser().absolute() for path in args.inputs]
    for path in inputs:
        if not path.is_file():
            raise ValueError(f"Input file not found: {path}")

    source_format = args.source_format
    if not source_format:
        source_formats = {FORMATS.get(path.suffix.lower()) for path in inputs}
        if None in source_formats or len(source_formats) != 1:
            raise ValueError(
                "Input format is unknown or inconsistent. Specify --from for a common "
                "input format, or convert different formats separately first."
            )
        source_format = source_formats.pop()

    output = None
    target_format = args.target_format
    if args.output not in (None, "-"):
        output = Path(os.path.abspath(Path(args.output).expanduser()))
        if output.suffix.lower() == ".pdf":
            raise ValueError("Use a native toolchain or Pandoc with an explicit PDF engine for PDF.")
        if not output.parent.is_dir():
            raise ValueError(f"Output directory not found: {output.parent}")
        if output.is_dir():
            raise ValueError(f"Output is a directory: {output}")
        if output.exists() and any(output.samefile(path) for path in inputs):
            raise ValueError(f"Output must differ from all input files: {output}")
        if not args.overwrite and os.path.lexists(output):
            raise ValueError(f"Output already exists: {output}. Use --overwrite to replace it.")
        if not target_format:
            suffix = output.suffix.lower()
            target_format = "plain" if suffix == ".txt" else FORMATS.get(suffix)
            if not target_format:
                raise ValueError("Output format is unknown. Specify --to FORMAT.")
    target_format = target_format or "html"
    if target_format.lower() == "pdf":
        raise ValueError("Use a native toolchain or Pandoc with an explicit PDF engine for PDF.")

    resource_paths = [path.expanduser().resolve() for path in args.resource_path]
    for path in resource_paths:
        if not path.is_dir():
            raise ValueError(f"Resource directory not found: {path}")
    resource_paths.extend(path.parent for path in inputs)
    resource_paths.append(Path.cwd())
    search_path = os.pathsep.join(str(path) for path in dict.fromkeys(resource_paths))
    command = [
        find_pandoc(args.pandoc),
        "--from", source_format,
        "--to", target_format,
        "--resource-path", search_path,
    ]
    if args.standalone or args.embed_resources:
        command.append("--standalone")
    if args.file_scope:
        command.append("--file-scope")
    if args.embed_resources:
        command.append("--embed-resources")
    if target_format.split("+", 1)[0].split("-", 1)[0] == "latex":
        # Write code as verbatim so a later Pandoc conversion can read it back.
        help_text = subprocess.run([command[0], "--help"], stdout=subprocess.PIPE).stdout
        if b"--syntax-highlighting" in help_text:
            command.append("--syntax-highlighting=none")
        else:
            command.append("--no-highlight")
    command.extend(str(path) for path in inputs)
    working_dir = inputs[0].parent

    if output is None:
        if args.output == "-":
            command.extend(["--output", "-"])
        return subprocess.run(command, cwd=working_dir).returncode

    # Publish after Pandoc succeeds so an existing file survives a conversion error.
    with tempfile.TemporaryDirectory(prefix=".pandoc-", dir=output.parent) as temp_dir:
        staged_output = Path(temp_dir) / output.name
        command.extend(["--output", str(staged_output)])
        result = subprocess.run(command, cwd=working_dir)
        if result.returncode != 0:
            return result.returncode
        if not staged_output.is_file():
            raise ValueError("Pandoc did not produce a single output file.")
        if args.overwrite:
            staged_output.replace(output)
        else:
            # Both methods fail if another process created the destination meanwhile.
            if os.name == "nt":
                staged_output.rename(output)
            else:
                os.link(staged_output, output)
    return 0


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog=(
            "Pandoc resolves resources from the first source's directory and the search "
            "paths. Relative links in text output are not automatically relocated."
        ),
    )
    parser.add_argument("inputs", nargs="+", type=Path, help="local input files in reading order")
    parser.add_argument("-o", "--output", help="destination file, or - for standard output")
    parser.add_argument("-f", "--from", dest="source_format", help="Pandoc reader and extensions")
    parser.add_argument("-t", "--to", dest="target_format", help="Pandoc writer and extensions")
    parser.add_argument("-s", "--standalone", action="store_true", help="write a complete document")
    parser.add_argument("--file-scope", action="store_true", help="parse each input independently")
    parser.add_argument("--embed-resources", action="store_true", help="embed resources in standalone HTML")
    parser.add_argument("--resource-path", metavar="DIR", action="append", type=Path, default=[])
    parser.add_argument("--pandoc", metavar="PATH", help="Pandoc executable to use")
    parser.add_argument("--overwrite", action="store_true", help="replace an existing destination file")
    args = parser.parse_args()

    try:
        return convert(args)
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    raise SystemExit(main())

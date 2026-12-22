# Mac Mini AI Lab

A native macOS research workstation for local inference, document workflows and comparisons with [TrashCan AI](https://github.com/lyakov/trashcan-ai). Hardware testing is pending.

Start with [Build Guide](manuals/Build-Guide.md). For daily work use the [User Manual](manuals/User-Manual.md). For recovery and maintenance see the [Administrator Manual](manuals/Administrator-Manual.md).

## Source chapters

- [Overview](docs/00-overview.md)
- [1. Inspect before opening](docs/01-inspection.md)
- [2. Boot the Mac by itself](docs/02-macos.md)
- [3. Assemble the OWC Express 1M2](docs/03-assembly.md)
- [4. Identify, format and validate the SSD](docs/04-disk.md)
- [5. Organize storage and recovery](docs/05-storage.md)
- [6. Install the minimum toolchain](docs/06-tools.md)
- [7. Start a separate local Git repository](docs/07-repository.md)
- [8. Run the first local model](docs/08-inference.md)
- [9. Capture the first benchmark](docs/09-benchmark.md)
- [10. Compare with TrashCan AI](docs/10-comparison.md)
- [11. Build the first useful PM workflow](docs/11-workflows.md)
- [12. Retrieval and automation experiments](docs/12-retrieval.md)
- [13. Daily operation and recovery](docs/13-operations.md)
- [14. Release record](docs/14-release.md)

## Updating the manuals

Edit the numbered Markdown chapters. From the repository root run the following with Python 3.9 or later. No third-party packages are required.

~~~sh
python3 scripts/build_manuals.py
python3 scripts/build_manuals.py --check
~~~

Commit the reviewed chapters and regenerated manuals together. If adding a chapter, extend the chapter range and assign it in the script. Section 7 describes setup from scratch. When using this package, keep the supplied README and skip the commands that create a replacement README. Review the files before publishing.

## License

The original code and documentation are available under the [MIT License](LICENSE). Third-party tools, datasets and model weights retain their own licenses.

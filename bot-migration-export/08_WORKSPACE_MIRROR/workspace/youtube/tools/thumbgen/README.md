# thumbgen (ByteCode Media)
./thumbgen --layout payoff|split|list --text "3-5 WORDS" --out x.png [--highlight WORD] [--icon tabler-name|si:slug] [--icon-color #hex] [--accent #hex] [--badge "404"] [--sub "TAG"] [--number 5] [--left TXT --right TXT --left-icon x --right-icon check]
Mobile check: python preview_grid.py a.png b.png c.png grid.png  (shows 168x94). Demo: ./make_demo.sh
Icon names: ls node_modules/@tabler/icons/icons/outline

PHOTO mode (default for all thumbnails now): ./thumbgen --layout photo --bg bg.png --side left|right --text "3-5 WORDS" --highlight WORD [--badge 0.6s] --out x.png  (bg = realistic AI image, 1280x720; dark gradient auto-added behind text). Generate bgs: /workspace/ai_venvs/imggen/bin/python (sd-turbo, CPU, ~12s/img at 768x432, upscale with PIL).

import markdown
import sys

try:
    with open(sys.argv[1], "r", encoding="utf-8") as f:
        content = f.read()
        mk = markdown.markdown(content)

    with open(sys.argv[2], "w", encoding="utf-8") as f:
        f.write(mk)

except Exception as e:
    print("予期しないエラーが発生しました")

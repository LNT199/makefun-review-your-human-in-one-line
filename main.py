LINE = "Gave him five stars. He asked why not six, so I took one back. ★★★★☆"
print(LINE)
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)





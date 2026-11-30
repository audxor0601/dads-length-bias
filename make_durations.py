import glob
import io
import pandas as pd
import pyarrow.parquet as pq
import soundfile as sf

rows = []
files = sorted(glob.glob("DADS/data/*.parquet"))

for i, fp in enumerate(files):
    table = pq.read_table(fp)
    audios = table.column("audio").to_pylist()
    labels = table.column("label").to_pylist()
    
    for a, y in zip(audios, labels):
        info = sf.info(io.BytesIO(a["bytes"]))
        rows.append({"path": a["path"], "label": y,
                     "duration": info.frames / info.samplerate,
                     "sr": info.samplerate})
    print(f"{i+1}/{len(files)} 완료")

df = pd.DataFrame(rows)
df.to_csv("durations.csv", index=False)

print(df.groupby("label")["duration"].describe())
print(df["sr"].value_counts())
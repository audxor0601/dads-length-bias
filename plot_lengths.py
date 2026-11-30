# 필요한 Module Import
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

# 한글 설정
plt.rcParams["font.family"] = "AppleGothic"
plt.rcParams["axes.unicode_minus"] = False

# 데이터 준비
df = pd.read_csv("durations.csv")
bins = np.logspace(np.log10(0.02), np.log10(320), 60) # 0.02~320초 => 60칸으로 분할

# 도화지 준비
fig, ax = plt.subplots(figsize=(8, 4.5))

# 그리기
ax.hist(df[df.label == 1].duration, bins=bins, alpha=0.6, label="드론 (163,591개)")
ax.hist(df[df.label == 0].duration, bins=bins, alpha=0.6, label="드론 아님 (16,729개)")
ax.axvline(1.026, color="red", linestyle="--", label="길이 기준 1.026초")

# 눈금 + 글자
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("파일 길이 (초, 로그 눈금)")
ax.set_ylabel("파일 수 (로그 눈금)")
ax.set_title("DADS 파일 길이 분포: 길이만으로 재현율 99.8%, 오경보율 3.3%")
ax.legend()

# 저장
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
fig.tight_layout()
fig.savefig("fig1_length_distribution.png", dpi=200)
print("저장 완료")

plt.show()

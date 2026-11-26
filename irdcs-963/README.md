# 9-6-3 区间覆盖猜想

对每个整数 n ≥ 25，都能用模数互异的同余类把 1 到 n 恰好覆盖一次，每个同余类至少出现两次，而且有三个相邻位置的模数依次是 9、6、3。长度 24 无解。Lyman、Morris 和 Toomey 在 2012 年提出了这个猜想。[原文，猜想 1](https://www.laura-lyman.com/uploads/3/9/7/4/39745896/correctirdcspaper.pdf)

这里给出一份计算机辅助的构造性证明。递推覆盖所有 n ≥ 25，有限个起始构造可以逐点复核。另一个结论是，对每个 n ≥ 17，都有一套最小模数至少为 4 的覆盖，且在 n = 17 时无法提高到 5。[完整证明（PDF）](IRDCS-963-Proof.pdf) · [下载证明、证书和验证代码（ZIP）](IRDCS-963-Certificates.zip)

## 复核

解压 ZIP 后，在解压目录运行以下命令。Python 3.8 或更新版本即可，所用模块均来自标准库。

```sh
python3 audit.py
python3 irdcs_963_certificate.py 25
python3 irdcs_963_certificate.py 734
python3 audit.py --min4 489
```

第一条命令复核全部 1,067 份有限证书，并穷举两个无解的边界情形。后面三条分别生成长度 25、734 的 9-6-3 覆盖和长度 489 的最小模数至少为 4 的覆盖。生成结果使用区间 [1,n]。

595 份证书存放在 `irdcs_963_certificate.py` 中，另外 472 份存放在 `min4_compact.txt` 中。`audit.py` 直接读取证书并核对每个整数的覆盖次数。

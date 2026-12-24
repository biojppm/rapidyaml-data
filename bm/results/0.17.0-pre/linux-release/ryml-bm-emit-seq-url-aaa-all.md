## emit benchmark: seq-url-aaa

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-seq-url-aaa-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-seq-url-aaa-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: seq-url-aaa

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-seq-url-aaa-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-url-aaa-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-url-aaa: MB/s](./ryml-bm-emit-seq-url-aaa-all-mega_bytes_per_second.png)](./ryml-bm-emit-seq-url-aaa-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-url-aaa: CPU time](./ryml-bm-emit-seq-url-aaa-all-cpu_time_ms.png)](./ryml-bm-emit-seq-url-aaa-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                         emit benchmark: seq-url-aaa                                          |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  978.28 | 120.21x | 11920.84% |          0.80 |       0.01x |     -99.17% |
| ryml_yaml_ievt_str               | 1090.93 | 134.05x | 13305.06% |          0.71 |       0.01x |     -99.25% |
| ryml_yaml_ievt_ostream           |  804.03 |  98.80x |  9779.77% |          0.97 |       0.01x |     -98.99% |
| ryml_yaml_ievt_ofstream          |  715.20 |  87.88x |  8688.16% |          1.09 |       0.01x |     -98.86% |
| ryml_yaml_ievt_file              |  748.15 |  91.93x |  9093.11% |          1.04 |       0.01x |     -98.91% |
| ryml_yaml_ievt_str_file          | 1018.30 | 125.13x | 12412.65% |          0.77 |       0.01x |     -99.20% |
| ryml_yaml_tree_str_reserve       | 1134.87 | 139.45x | 13844.96% |          0.69 |       0.01x |     -99.28% |
| ryml_yaml_tree_str               | 1180.14 | 145.01x | 14401.24% |          0.66 |       0.01x |     -99.31% |
| ryml_yaml_tree_ostream           |  766.40 |  94.17x |  9317.29% |          1.02 |       0.01x |     -98.94% |
| ryml_yaml_tree_ofstream          |  726.03 |  89.21x |  8821.28% |          1.07 |       0.01x |     -98.88% |
| ryml_yaml_tree_file              |  783.57 |  96.28x |  9528.29% |          1.00 |       0.01x |     -98.96% |
| ryml_yaml_tree_str_file          | 1071.78 | 131.70x | 13069.74% |          0.73 |       0.01x |     -99.24% |
| ryml_yaml_ievt_nosty_str_reserve | 1005.43 | 123.55x | 12254.50% |          0.78 |       0.01x |     -99.19% |
| ryml_yaml_ievt_nosty_str         |  516.98 |  63.52x |  6252.49% |          1.51 |       0.02x |     -98.43% |
| ryml_yaml_ievt_nosty_ostream     |  388.93 |  47.79x |  4679.03% |          2.01 |       0.02x |     -97.91% |
| ryml_yaml_ievt_nosty_ofstream    |  418.98 |  51.48x |  5048.28% |          1.86 |       0.02x |     -98.06% |
| ryml_yaml_ievt_nosty_file        |  399.61 |  49.10x |  4810.37% |          1.95 |       0.02x |     -97.96% |
| ryml_yaml_ievt_nosty_str_file    |  498.67 |  61.27x |  6027.48% |          1.56 |       0.02x |     -98.37% |
| ryml_yaml_tree_nosty_str_reserve | 1133.29 | 139.26x | 13825.66% |          0.69 |       0.01x |     -99.28% |
| ryml_yaml_tree_nosty_str         |  498.20 |  61.22x |  6021.74% |          1.57 |       0.02x |     -98.37% |
| ryml_yaml_tree_nosty_ostream     |  409.79 |  50.35x |  4935.40% |          1.90 |       0.02x |     -98.01% |
| ryml_yaml_tree_nosty_ofstream    |  391.17 |  48.07x |  4706.55% |          1.99 |       0.02x |     -97.92% |
| ryml_yaml_tree_nosty_file        |  414.45 |  50.93x |  4992.71% |          1.88 |       0.02x |     -98.04% |
| ryml_yaml_tree_nosty_str_file    |  477.08 |  58.62x |  5762.23% |          1.63 |       0.02x |     -98.29% |
| fyaml_str_reserve                |   43.87 |   5.39x |   439.03% |         17.78 |       0.19x |     -81.45% |
| fyaml_str                        |   43.82 |   5.38x |   438.47% |         17.80 |       0.19x |     -81.43% |
| fyaml_ostream                    |   41.89 |   5.15x |   414.70% |         18.62 |       0.19x |     -80.57% |
| yamlcpp_                         |    8.14 |   1.00x |     0.00% |         95.84 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


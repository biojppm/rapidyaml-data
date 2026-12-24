## emit benchmark: seq-c4k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-seq-c4k-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-seq-c4k-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: seq-c4k

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-seq-c4k-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-c4k-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-c4k: MB/s](./ryml-bm-emit-seq-c4k-all-mega_bytes_per_second.png)](./ryml-bm-emit-seq-c4k-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-c4k: CPU time](./ryml-bm-emit-seq-c4k-all-cpu_time_ms.png)](./ryml-bm-emit-seq-c4k-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                           emit benchmark: seq-c4k                                            |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1790.32 | 216.82x | 21581.76% |          0.46 |       0.00x |     -99.54% |
| ryml_yaml_ievt_str               | 2044.49 | 247.60x | 24659.82% |          0.40 |       0.00x |     -99.60% |
| ryml_yaml_ievt_ostream           | 2330.82 | 282.27x | 28127.46% |          0.35 |       0.00x |     -99.65% |
| ryml_yaml_ievt_ofstream          | 2086.34 | 252.67x | 25166.76% |          0.39 |       0.00x |     -99.60% |
| ryml_yaml_ievt_file              | 1634.23 | 197.91x | 19691.39% |          0.50 |       0.01x |     -99.49% |
| ryml_yaml_ievt_str_file          | 1807.06 | 218.84x | 21784.43% |          0.45 |       0.00x |     -99.54% |
| ryml_yaml_tree_str_reserve       | 2438.65 | 295.33x | 29433.38% |          0.34 |       0.00x |     -99.66% |
| ryml_yaml_tree_str               | 2665.94 | 322.86x | 32185.93% |          0.31 |       0.00x |     -99.69% |
| ryml_yaml_tree_ostream           | 2307.69 | 279.47x | 27847.39% |          0.36 |       0.00x |     -99.64% |
| ryml_yaml_tree_ofstream          | 2075.21 | 251.32x | 25031.96% |          0.40 |       0.00x |     -99.60% |
| ryml_yaml_tree_file              | 2054.54 | 248.82x | 24781.64% |          0.40 |       0.00x |     -99.60% |
| ryml_yaml_tree_str_file          | 2297.05 | 278.19x | 27718.51% |          0.36 |       0.00x |     -99.64% |
| ryml_yaml_ievt_nosty_str_reserve | 1789.53 | 216.72x | 21572.13% |          0.46 |       0.00x |     -99.54% |
| ryml_yaml_ievt_nosty_str         | 1348.41 | 163.30x | 16230.00% |          0.61 |       0.01x |     -99.39% |
| ryml_yaml_ievt_nosty_ostream     | 1473.34 | 178.43x | 17742.97% |          0.56 |       0.01x |     -99.44% |
| ryml_yaml_ievt_nosty_ofstream    | 1365.72 | 165.40x | 16439.64% |          0.60 |       0.01x |     -99.40% |
| ryml_yaml_ievt_nosty_file        | 1154.69 | 139.84x | 13883.93% |          0.71 |       0.01x |     -99.28% |
| ryml_yaml_ievt_nosty_str_file    | 1240.69 | 150.25x | 14925.42% |          0.66 |       0.01x |     -99.33% |
| ryml_yaml_tree_nosty_str_reserve | 2443.72 | 295.95x | 29494.77% |          0.34 |       0.00x |     -99.66% |
| ryml_yaml_tree_nosty_str         | 1588.97 | 192.43x | 19143.33% |          0.52 |       0.01x |     -99.48% |
| ryml_yaml_tree_nosty_ostream     | 1472.42 | 178.32x | 17731.86% |          0.56 |       0.01x |     -99.44% |
| ryml_yaml_tree_nosty_ofstream    | 1362.94 | 165.06x | 16405.99% |          0.60 |       0.01x |     -99.39% |
| ryml_yaml_tree_nosty_file        | 1352.13 | 163.75x | 16274.97% |          0.61 |       0.01x |     -99.39% |
| ryml_yaml_tree_nosty_str_file    | 1450.66 | 175.68x | 17468.30% |          0.57 |       0.01x |     -99.43% |
| fyaml_str_reserve                |   45.51 |   5.51x |   451.18% |         18.01 |       0.18x |     -81.86% |
| fyaml_str                        |   45.61 |   5.52x |   452.34% |         17.97 |       0.18x |     -81.90% |
| fyaml_ostream                    |   45.68 |   5.53x |   453.20% |         17.95 |       0.18x |     -81.92% |
| yamlcpp_                         |    8.26 |   1.00x |     0.00% |         99.28 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


## emit benchmark: seq-c256

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-seq-c256-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-seq-c256-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: seq-c256

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-seq-c256-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-c256-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-c256: MB/s](./ryml-bm-emit-seq-c256-all-mega_bytes_per_second.png)](./ryml-bm-emit-seq-c256-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-c256: CPU time](./ryml-bm-emit-seq-c256-all-cpu_time_ms.png)](./ryml-bm-emit-seq-c256-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                           emit benchmark: seq-c256                                           |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1560.21 | 189.41x | 18841.10% |          0.50 |       0.01x |     -99.47% |
| ryml_yaml_ievt_str               | 1834.93 | 222.76x | 22176.19% |          0.42 |       0.00x |     -99.55% |
| ryml_yaml_ievt_ostream           | 1832.64 | 222.48x | 22148.38% |          0.42 |       0.00x |     -99.55% |
| ryml_yaml_ievt_ofstream          | 1637.57 | 198.80x | 19780.20% |          0.47 |       0.01x |     -99.50% |
| ryml_yaml_ievt_file              | 1371.86 | 166.54x | 16554.41% |          0.57 |       0.01x |     -99.40% |
| ryml_yaml_ievt_str_file          | 1632.93 | 198.24x | 19723.89% |          0.48 |       0.01x |     -99.50% |
| ryml_yaml_tree_str_reserve       | 2132.63 | 258.90x | 25790.24% |          0.36 |       0.00x |     -99.61% |
| ryml_yaml_tree_str               | 2331.41 | 283.03x | 28203.44% |          0.33 |       0.00x |     -99.65% |
| ryml_yaml_tree_ostream           | 1834.47 | 222.71x | 22170.58% |          0.42 |       0.00x |     -99.55% |
| ryml_yaml_tree_ofstream          | 1635.90 | 198.60x | 19759.87% |          0.47 |       0.01x |     -99.50% |
| ryml_yaml_tree_file              | 1672.12 | 203.00x | 20199.66% |          0.46 |       0.00x |     -99.51% |
| ryml_yaml_tree_str_file          | 1956.52 | 237.52x | 23652.29% |          0.40 |       0.00x |     -99.58% |
| ryml_yaml_ievt_nosty_str_reserve | 1598.01 | 194.00x | 19299.96% |          0.49 |       0.01x |     -99.48% |
| ryml_yaml_ievt_nosty_str         | 1130.18 | 137.20x | 13620.45% |          0.69 |       0.01x |     -99.27% |
| ryml_yaml_ievt_nosty_ostream     | 1109.28 | 134.67x | 13366.77% |          0.70 |       0.01x |     -99.26% |
| ryml_yaml_ievt_nosty_ofstream    | 1057.09 | 128.33x | 12733.14% |          0.74 |       0.01x |     -99.22% |
| ryml_yaml_ievt_nosty_file        |  926.69 | 112.50x | 11150.02% |          0.84 |       0.01x |     -99.11% |
| ryml_yaml_ievt_nosty_str_file    | 1023.57 | 124.26x | 12326.14% |          0.76 |       0.01x |     -99.20% |
| ryml_yaml_tree_nosty_str_reserve | 2160.00 | 262.23x | 26122.57% |          0.36 |       0.00x |     -99.62% |
| ryml_yaml_tree_nosty_str         | 1255.60 | 152.43x | 15143.10% |          0.62 |       0.01x |     -99.34% |
| ryml_yaml_tree_nosty_ostream     | 1110.92 | 134.87x | 13386.61% |          0.70 |       0.01x |     -99.26% |
| ryml_yaml_tree_nosty_ofstream    | 1016.96 | 123.46x | 12245.90% |          0.76 |       0.01x |     -99.19% |
| ryml_yaml_tree_nosty_file        | 1036.63 | 125.85x | 12484.78% |          0.75 |       0.01x |     -99.21% |
| ryml_yaml_tree_nosty_str_file    | 1112.45 | 135.05x | 13405.16% |          0.70 |       0.01x |     -99.26% |
| fyaml_str_reserve                |   44.42 |   5.39x |   439.31% |         17.49 |       0.19x |     -81.46% |
| fyaml_str                        |   44.60 |   5.42x |   441.50% |         17.42 |       0.18x |     -81.53% |
| fyaml_ostream                    |   43.88 |   5.33x |   432.75% |         17.71 |       0.19x |     -81.23% |
| yamlcpp_                         |    8.24 |   1.00x |     0.00% |         94.33 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


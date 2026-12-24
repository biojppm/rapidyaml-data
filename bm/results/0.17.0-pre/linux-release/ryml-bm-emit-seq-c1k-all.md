## emit benchmark: seq-c1k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-seq-c1k-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-seq-c1k-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: seq-c1k

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-seq-c1k-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-c1k-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-c1k: MB/s](./ryml-bm-emit-seq-c1k-all-mega_bytes_per_second.png)](./ryml-bm-emit-seq-c1k-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-c1k: CPU time](./ryml-bm-emit-seq-c1k-all-cpu_time_ms.png)](./ryml-bm-emit-seq-c1k-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                           emit benchmark: seq-c1k                                            |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1777.71 | 216.52x | 21551.53% |          0.46 |       0.00x |     -99.54% |
| ryml_yaml_ievt_str               | 2033.18 | 247.63x | 24663.06% |          0.40 |       0.00x |     -99.60% |
| ryml_yaml_ievt_ostream           | 2263.87 | 275.73x | 27472.76% |          0.36 |       0.00x |     -99.64% |
| ryml_yaml_ievt_ofstream          | 1943.67 | 236.73x | 23572.81% |          0.42 |       0.00x |     -99.58% |
| ryml_yaml_ievt_file              | 1569.09 | 191.11x | 19010.71% |          0.52 |       0.01x |     -99.48% |
| ryml_yaml_ievt_str_file          | 1764.68 | 214.93x | 21392.80% |          0.47 |       0.00x |     -99.53% |
| ryml_yaml_tree_str_reserve       | 2422.84 | 295.09x | 29408.91% |          0.34 |       0.00x |     -99.66% |
| ryml_yaml_tree_str               | 2643.92 | 322.02x | 32101.57% |          0.31 |       0.00x |     -99.69% |
| ryml_yaml_tree_ostream           | 2215.95 | 269.89x | 26889.09% |          0.37 |       0.00x |     -99.63% |
| ryml_yaml_tree_ofstream          | 1965.83 | 239.43x | 23842.75% |          0.42 |       0.00x |     -99.58% |
| ryml_yaml_tree_file              | 1974.01 | 240.42x | 23942.33% |          0.42 |       0.00x |     -99.58% |
| ryml_yaml_tree_str_file          | 2259.26 | 275.17x | 27416.60% |          0.36 |       0.00x |     -99.64% |
| ryml_yaml_ievt_nosty_str_reserve | 1774.76 | 216.16x | 21515.68% |          0.46 |       0.00x |     -99.54% |
| ryml_yaml_ievt_nosty_str         | 1297.31 | 158.01x | 15700.52% |          0.63 |       0.01x |     -99.37% |
| ryml_yaml_ievt_nosty_ostream     | 1387.18 | 168.95x | 16795.14% |          0.59 |       0.01x |     -99.41% |
| ryml_yaml_ievt_nosty_ofstream    | 1276.68 | 155.49x | 15449.31% |          0.64 |       0.01x |     -99.36% |
| ryml_yaml_ievt_nosty_file        | 1076.13 | 131.07x | 13006.71% |          0.76 |       0.01x |     -99.24% |
| ryml_yaml_ievt_nosty_str_file    | 1183.31 | 144.12x | 14312.14% |          0.69 |       0.01x |     -99.31% |
| ryml_yaml_tree_nosty_str_reserve | 2329.75 | 283.75x | 28275.14% |          0.35 |       0.00x |     -99.65% |
| ryml_yaml_tree_nosty_str         | 1452.00 | 176.85x | 17584.60% |          0.57 |       0.01x |     -99.43% |
| ryml_yaml_tree_nosty_ostream     | 1395.73 | 169.99x | 16899.18% |          0.59 |       0.01x |     -99.41% |
| ryml_yaml_tree_nosty_ofstream    | 1277.44 | 155.58x | 15458.49% |          0.64 |       0.01x |     -99.36% |
| ryml_yaml_tree_nosty_file        | 1218.06 | 148.35x | 14735.37% |          0.67 |       0.01x |     -99.33% |
| ryml_yaml_tree_nosty_str_file    | 1322.17 | 161.03x | 16003.30% |          0.62 |       0.01x |     -99.38% |
| fyaml_str_reserve                |   43.55 |   5.30x |   430.42% |         18.87 |       0.19x |     -81.15% |
| fyaml_str                        |   44.66 |   5.44x |   443.92% |         18.40 |       0.18x |     -81.61% |
| fyaml_ostream                    |   44.74 |   5.45x |   444.87% |         18.37 |       0.18x |     -81.65% |
| yamlcpp_                         |    8.21 |   1.00x |     0.00% |        100.07 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


## emit benchmark: dq-prefixrep128

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dq-prefixrep128-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dq-prefixrep128-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dq-prefixrep128

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dq-prefixrep128-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dq-prefixrep128-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-prefixrep128: MB/s](./ryml-bm-emit-dq-prefixrep128-all-mega_bytes_per_second.png)](./ryml-bm-emit-dq-prefixrep128-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-prefixrep128: CPU time](./ryml-bm-emit-dq-prefixrep128-all-cpu_time_ms.png)](./ryml-bm-emit-dq-prefixrep128-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                       emit benchmark: dq-prefixrep128                                       |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  759.97 |  10.66x |  966.27% |          0.96 |       0.09x |     -90.62% |
| ryml_yaml_ievt_str               |  805.21 |  11.30x | 1029.74% |          0.91 |       0.09x |     -91.15% |
| ryml_yaml_ievt_ostream           |  672.35 |   9.43x |  843.33% |          1.09 |       0.11x |     -89.40% |
| ryml_yaml_ievt_ofstream          |  798.58 |  11.20x | 1020.43% |          0.92 |       0.09x |     -91.07% |
| ryml_yaml_ievt_file              |  613.05 |   8.60x |  760.13% |          1.19 |       0.12x |     -88.37% |
| ryml_yaml_ievt_str_file          |  762.84 |  10.70x |  970.30% |          0.96 |       0.09x |     -90.66% |
| ryml_yaml_tree_str_reserve       | 1125.71 |  15.79x | 1479.42% |          0.65 |       0.06x |     -93.67% |
| ryml_yaml_tree_str               | 1180.96 |  16.57x | 1556.94% |          0.62 |       0.06x |     -93.96% |
| ryml_yaml_tree_ostream           |  680.52 |   9.55x |  854.80% |          1.07 |       0.10x |     -89.53% |
| ryml_yaml_tree_ofstream          |  608.38 |   8.54x |  753.57% |          1.20 |       0.12x |     -88.28% |
| ryml_yaml_tree_file              |  609.80 |   8.56x |  755.57% |          1.20 |       0.12x |     -88.31% |
| ryml_yaml_tree_str_file          | 1089.94 |  15.29x | 1429.23% |          0.67 |       0.07x |     -93.46% |
| ryml_yaml_ievt_nosty_str_reserve |  745.95 |  10.47x |  946.59% |          0.98 |       0.10x |     -90.45% |
| ryml_yaml_ievt_nosty_str         |  762.69 |  10.70x |  970.08% |          0.96 |       0.09x |     -90.65% |
| ryml_yaml_ievt_nosty_ostream     |  626.57 |   8.79x |  779.10% |          1.17 |       0.11x |     -88.62% |
| ryml_yaml_ievt_nosty_ofstream    |  761.01 |  10.68x |  967.72% |          0.96 |       0.09x |     -90.63% |
| ryml_yaml_ievt_nosty_file        |  575.93 |   8.08x |  708.05% |          1.27 |       0.12x |     -87.62% |
| ryml_yaml_ievt_nosty_str_file    |  747.58 |  10.49x |  948.89% |          0.98 |       0.10x |     -90.47% |
| ryml_yaml_tree_nosty_str_reserve | 1090.23 |  15.30x | 1429.63% |          0.67 |       0.07x |     -93.46% |
| ryml_yaml_tree_nosty_str         | 1153.79 |  16.19x | 1518.81% |          0.63 |       0.06x |     -93.82% |
| ryml_yaml_tree_nosty_ostream     |  663.26 |   9.31x |  830.58% |          1.10 |       0.11x |     -89.25% |
| ryml_yaml_tree_nosty_ofstream    |  593.86 |   8.33x |  733.20% |          1.23 |       0.12x |     -88.00% |
| ryml_yaml_tree_nosty_file        |  602.07 |   8.45x |  744.73% |          1.21 |       0.12x |     -88.16% |
| ryml_yaml_tree_nosty_str_file    | 1074.48 |  15.08x | 1407.54% |          0.68 |       0.07x |     -93.37% |
| fyaml_str_reserve                |   61.63 |   0.86x |  -13.53% |         11.87 |       1.16x |      15.64% |
| fyaml_str                        |   61.41 |   0.86x |  -13.84% |         11.91 |       1.16x |      16.07% |
| fyaml_ostream                    |   61.20 |   0.86x |  -14.13% |         11.95 |       1.16x |      16.45% |
| yamlcpp_                         |   71.27 |   1.00x |    0.00% |         10.26 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```


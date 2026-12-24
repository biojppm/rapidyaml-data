## emit benchmark: mid-colon

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-mid-colon-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-mid-colon-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: mid-colon

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-mid-colon-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-mid-colon-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-mid-colon: MB/s](./ryml-bm-emit-mid-colon-all-mega_bytes_per_second.png)](./ryml-bm-emit-mid-colon-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-mid-colon: CPU time](./ryml-bm-emit-mid-colon-all-cpu_time_ms.png)](./ryml-bm-emit-mid-colon-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                          emit benchmark: mid-colon                                          |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  693.37 |  80.86x | 7985.80% |          0.98 |       0.01x |     -98.76% |
| ryml_yaml_ievt_str               |  725.37 |  84.59x | 8358.96% |          0.94 |       0.01x |     -98.82% |
| ryml_yaml_ievt_ostream           |  423.86 |  49.43x | 4842.87% |          1.60 |       0.02x |     -97.98% |
| ryml_yaml_ievt_ofstream          |  380.15 |  44.33x | 4333.18% |          1.79 |       0.02x |     -97.74% |
| ryml_yaml_ievt_file              |  430.45 |  50.20x | 4919.72% |          1.58 |       0.02x |     -98.01% |
| ryml_yaml_ievt_str_file          |  687.68 |  80.19x | 7919.45% |          0.99 |       0.01x |     -98.75% |
| ryml_yaml_tree_str_reserve       |  697.47 |  81.34x | 8033.57% |          0.97 |       0.01x |     -98.77% |
| ryml_yaml_tree_str               |  716.08 |  83.51x | 8250.57% |          0.95 |       0.01x |     -98.80% |
| ryml_yaml_tree_ostream           |  488.19 |  56.93x | 5593.11% |          1.39 |       0.02x |     -98.24% |
| ryml_yaml_tree_ofstream          |  432.63 |  50.45x | 4945.19% |          1.57 |       0.02x |     -98.02% |
| ryml_yaml_tree_file              |  497.93 |  58.07x | 5706.63% |          1.36 |       0.02x |     -98.28% |
| ryml_yaml_tree_str_file          |  678.66 |  79.14x | 7814.24% |          1.00 |       0.01x |     -98.74% |
| ryml_yaml_ievt_nosty_str_reserve |  692.81 |  80.79x | 7979.25% |          0.98 |       0.01x |     -98.76% |
| ryml_yaml_ievt_nosty_str         |  320.84 |  37.42x | 3641.51% |          2.12 |       0.03x |     -97.33% |
| ryml_yaml_ievt_nosty_ostream     |  268.67 |  31.33x | 3033.08% |          2.53 |       0.03x |     -96.81% |
| ryml_yaml_ievt_nosty_ofstream    |  249.89 |  29.14x | 2814.09% |          2.72 |       0.03x |     -96.57% |
| ryml_yaml_ievt_nosty_file        |  256.37 |  29.90x | 2889.68% |          2.65 |       0.03x |     -96.66% |
| ryml_yaml_ievt_nosty_str_file    |  314.36 |  36.66x | 3565.97% |          2.16 |       0.03x |     -97.27% |
| ryml_yaml_tree_nosty_str_reserve |  699.31 |  81.55x | 8055.09% |          0.97 |       0.01x |     -98.77% |
| ryml_yaml_tree_nosty_str         |  338.17 |  39.44x | 3843.62% |          2.01 |       0.03x |     -97.46% |
| ryml_yaml_tree_nosty_ostream     |  288.55 |  33.65x | 3264.90% |          2.36 |       0.03x |     -97.03% |
| ryml_yaml_tree_nosty_ofstream    |  269.34 |  31.41x | 3040.95% |          2.52 |       0.03x |     -96.82% |
| ryml_yaml_tree_nosty_file        |  280.45 |  32.71x | 3170.54% |          2.42 |       0.03x |     -96.94% |
| ryml_yaml_tree_nosty_str_file    |  330.45 |  38.54x | 3753.56% |          2.06 |       0.03x |     -97.40% |
| fyaml_str_reserve                |  142.38 |  16.60x | 1560.39% |          4.77 |       0.06x |     -93.98% |
| fyaml_str                        |  151.56 |  17.67x | 1667.48% |          4.48 |       0.06x |     -94.34% |
| fyaml_ostream                    |  132.42 |  15.44x | 1444.23% |          5.13 |       0.06x |     -93.52% |
| yamlcpp_                         |    8.58 |   1.00x |    0.00% |         79.25 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```


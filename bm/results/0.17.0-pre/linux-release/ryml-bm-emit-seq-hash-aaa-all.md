## emit benchmark: seq-hash-aaa

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-seq-hash-aaa-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-seq-hash-aaa-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: seq-hash-aaa

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-seq-hash-aaa-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-hash-aaa-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-hash-aaa: MB/s](./ryml-bm-emit-seq-hash-aaa-all-mega_bytes_per_second.png)](./ryml-bm-emit-seq-hash-aaa-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-hash-aaa: CPU time](./ryml-bm-emit-seq-hash-aaa-all-cpu_time_ms.png)](./ryml-bm-emit-seq-hash-aaa-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                         emit benchmark: seq-hash-aaa                                         |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1159.92 | 141.35x | 14034.83% |          0.95 |       0.01x |     -99.29% |
| ryml_yaml_ievt_str               | 1244.31 | 151.63x | 15063.28% |          0.88 |       0.01x |     -99.34% |
| ryml_yaml_ievt_ostream           |  992.76 | 120.98x | 11997.82% |          1.11 |       0.01x |     -99.17% |
| ryml_yaml_ievt_ofstream          |  890.78 | 108.55x | 10755.04% |          1.23 |       0.01x |     -99.08% |
| ryml_yaml_ievt_file              |  883.09 | 107.61x | 10661.43% |          1.25 |       0.01x |     -99.07% |
| ryml_yaml_ievt_str_file          | 1143.26 | 139.32x | 13831.77% |          0.96 |       0.01x |     -99.28% |
| ryml_yaml_tree_str_reserve       | 1332.74 | 162.41x | 16140.82% |          0.83 |       0.01x |     -99.38% |
| ryml_yaml_tree_str               | 1409.37 | 171.75x | 17074.64% |          0.78 |       0.01x |     -99.42% |
| ryml_yaml_tree_ostream           |  968.15 | 117.98x | 11697.95% |          1.14 |       0.01x |     -99.15% |
| ryml_yaml_tree_ofstream          |  897.99 | 109.43x | 10842.89% |          1.22 |       0.01x |     -99.09% |
| ryml_yaml_tree_file              |  985.84 | 120.14x | 11913.54% |          1.12 |       0.01x |     -99.17% |
| ryml_yaml_tree_str_file          | 1267.36 | 154.44x | 15344.08% |          0.87 |       0.01x |     -99.35% |
| ryml_yaml_ievt_nosty_str_reserve | 1164.06 | 141.85x | 14085.33% |          0.94 |       0.01x |     -99.30% |
| ryml_yaml_ievt_nosty_str         |  475.64 |  57.96x |  5696.17% |          2.31 |       0.02x |     -98.27% |
| ryml_yaml_ievt_nosty_ostream     |  407.59 |  49.67x |  4866.86% |          2.70 |       0.02x |     -97.99% |
| ryml_yaml_ievt_nosty_ofstream    |  413.22 |  50.36x |  4935.55% |          2.66 |       0.02x |     -98.01% |
| ryml_yaml_ievt_nosty_file        |  406.30 |  49.51x |  4851.21% |          2.71 |       0.02x |     -97.98% |
| ryml_yaml_ievt_nosty_str_file    |  459.01 |  55.94x |  5493.57% |          2.40 |       0.02x |     -98.21% |
| ryml_yaml_tree_nosty_str_reserve | 1343.69 | 163.74x | 16274.27% |          0.82 |       0.01x |     -99.39% |
| ryml_yaml_tree_nosty_str         |  466.89 |  56.89x |  5589.48% |          2.36 |       0.02x |     -98.24% |
| ryml_yaml_tree_nosty_ostream     |  414.52 |  50.51x |  4951.36% |          2.65 |       0.02x |     -98.02% |
| ryml_yaml_tree_nosty_ofstream    |  406.73 |  49.56x |  4856.49% |          2.70 |       0.02x |     -97.98% |
| ryml_yaml_tree_nosty_file        |  410.84 |  50.07x |  4906.56% |          2.68 |       0.02x |     -98.00% |
| ryml_yaml_tree_nosty_str_file    |  448.00 |  54.59x |  5359.37% |          2.46 |       0.02x |     -98.17% |
| fyaml_str_reserve                |   45.39 |   5.53x |   453.07% |         24.24 |       0.18x |     -81.92% |
| fyaml_str                        |   45.57 |   5.55x |   455.28% |         24.14 |       0.18x |     -81.99% |
| fyaml_ostream                    |   43.72 |   5.33x |   432.83% |         25.16 |       0.19x |     -81.23% |
| yamlcpp_                         |    8.21 |   1.00x |     0.00% |        134.05 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


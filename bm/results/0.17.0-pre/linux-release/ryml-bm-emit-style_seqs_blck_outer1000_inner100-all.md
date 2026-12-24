## emit benchmark: style_seqs_blck_outer1000_inner100

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_seqs_blck_outer1000_inner100-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_seqs_blck_outer1000_inner100-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_seqs_blck_outer1000_inner100

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_seqs_blck_outer1000_inner100-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_seqs_blck_outer1000_inner100-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_blck_outer1000_inner100: MB/s](./ryml-bm-emit-style_seqs_blck_outer1000_inner100-all-mega_bytes_per_second.png)](./ryml-bm-emit-style_seqs_blck_outer1000_inner100-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_blck_outer1000_inner100: CPU time](./ryml-bm-emit-style_seqs_blck_outer1000_inner100-all-cpu_time_ms.png)](./ryml-bm-emit-style_seqs_blck_outer1000_inner100-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                              emit benchmark: style_seqs_blck_outer1000_inner100                             |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  532.81 |  54.12x | 5311.50% |          1.48 |       0.02x |     -98.15% |
| ryml_yaml_ievt_str               |  555.53 |  56.42x | 5542.22% |          1.42 |       0.02x |     -98.23% |
| ryml_yaml_ievt_ostream           |  212.69 |  21.60x | 2060.20% |          3.71 |       0.05x |     -95.37% |
| ryml_yaml_ievt_ofstream          |  207.21 |  21.04x | 2004.49% |          3.81 |       0.05x |     -95.25% |
| ryml_yaml_ievt_file              |  248.65 |  25.25x | 2425.45% |          3.17 |       0.04x |     -96.04% |
| ryml_yaml_ievt_str_file          |  534.32 |  54.27x | 5326.75% |          1.48 |       0.02x |     -98.16% |
| ryml_yaml_tree_str_reserve       |  513.73 |  52.18x | 5117.70% |          1.54 |       0.02x |     -98.08% |
| ryml_yaml_tree_str               |  527.39 |  53.56x | 5256.45% |          1.50 |       0.02x |     -98.13% |
| ryml_yaml_tree_ostream           |  220.64 |  22.41x | 2140.95% |          3.58 |       0.04x |     -95.54% |
| ryml_yaml_tree_ofstream          |  196.65 |  19.97x | 1897.22% |          4.01 |       0.05x |     -94.99% |
| ryml_yaml_tree_file              |  258.72 |  26.28x | 2527.71% |          3.05 |       0.04x |     -96.19% |
| ryml_yaml_tree_str_file          |  501.21 |  50.91x | 4990.52% |          1.57 |       0.02x |     -98.04% |
| ryml_yaml_ievt_nosty_str_reserve |  533.18 |  54.15x | 5315.17% |          1.48 |       0.02x |     -98.15% |
| ryml_yaml_ievt_nosty_str         |  377.06 |  38.30x | 3729.60% |          2.09 |       0.03x |     -97.39% |
| ryml_yaml_ievt_nosty_ostream     |  185.42 |  18.83x | 1783.23% |          4.26 |       0.05x |     -94.69% |
| ryml_yaml_ievt_nosty_ofstream    |  173.83 |  17.66x | 1665.54% |          4.54 |       0.06x |     -94.34% |
| ryml_yaml_ievt_nosty_file        |  202.91 |  20.61x | 1960.85% |          3.89 |       0.05x |     -95.15% |
| ryml_yaml_ievt_nosty_str_file    |  357.60 |  36.32x | 3531.92% |          2.21 |       0.03x |     -97.25% |
| ryml_yaml_tree_nosty_str_reserve |  514.36 |  52.24x | 5124.07% |          1.53 |       0.02x |     -98.09% |
| ryml_yaml_tree_nosty_str         |  361.60 |  36.73x | 3572.62% |          2.18 |       0.03x |     -97.28% |
| ryml_yaml_tree_nosty_ostream     |  187.12 |  19.00x | 1800.47% |          4.22 |       0.05x |     -94.74% |
| ryml_yaml_tree_nosty_ofstream    |  171.91 |  17.46x | 1646.01% |          4.59 |       0.06x |     -94.27% |
| ryml_yaml_tree_nosty_file        |  206.25 |  20.95x | 1994.73% |          3.83 |       0.05x |     -95.23% |
| ryml_yaml_tree_nosty_str_file    |  352.57 |  35.81x | 3480.85% |          2.24 |       0.03x |     -97.21% |
| fyaml_str_reserve                |   34.18 |   3.47x |  247.20% |         23.08 |       0.29x |     -71.20% |
| fyaml_str                        |   34.19 |   3.47x |  247.29% |         23.07 |       0.29x |     -71.21% |
| fyaml_ostream                    |   30.65 |   3.11x |  211.28% |         25.74 |       0.32x |     -67.87% |
| yamlcpp_                         |    9.85 |   1.00x |    0.00% |         80.13 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```


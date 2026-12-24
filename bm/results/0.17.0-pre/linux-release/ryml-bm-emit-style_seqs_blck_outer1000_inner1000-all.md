## emit benchmark: style_seqs_blck_outer1000_inner1000

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_seqs_blck_outer1000_inner1000-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_seqs_blck_outer1000_inner1000-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_seqs_blck_outer1000_inner1000

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_seqs_blck_outer1000_inner1000-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_seqs_blck_outer1000_inner1000-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_blck_outer1000_inner1000: MB/s](./ryml-bm-emit-style_seqs_blck_outer1000_inner1000-all-mega_bytes_per_second.png)](./ryml-bm-emit-style_seqs_blck_outer1000_inner1000-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_blck_outer1000_inner1000: CPU time](./ryml-bm-emit-style_seqs_blck_outer1000_inner1000-all-cpu_time_ms.png)](./ryml-bm-emit-style_seqs_blck_outer1000_inner1000-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                             emit benchmark: style_seqs_blck_outer1000_inner1000                             |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  537.18 |  56.34x | 5533.84% |         14.69 |       0.02x |     -98.23% |
| ryml_yaml_ievt_str               |  559.82 |  58.71x | 5771.30% |         14.09 |       0.02x |     -98.30% |
| ryml_yaml_ievt_ostream           |  212.08 |  22.24x | 2124.23% |         37.20 |       0.04x |     -95.50% |
| ryml_yaml_ievt_ofstream          |  204.93 |  21.49x | 2049.27% |         38.50 |       0.05x |     -95.35% |
| ryml_yaml_ievt_file              |  247.25 |  25.93x | 2493.10% |         31.91 |       0.04x |     -96.14% |
| ryml_yaml_ievt_str_file          |  532.89 |  55.89x | 5488.83% |         14.81 |       0.02x |     -98.21% |
| ryml_yaml_tree_str_reserve       |  425.20 |  44.59x | 4359.38% |         18.56 |       0.02x |     -97.76% |
| ryml_yaml_tree_str               |  423.16 |  44.38x | 4337.99% |         18.65 |       0.02x |     -97.75% |
| ryml_yaml_tree_ostream           |  205.50 |  21.55x | 2055.24% |         38.39 |       0.05x |     -95.36% |
| ryml_yaml_tree_ofstream          |  194.90 |  20.44x | 1944.05% |         40.48 |       0.05x |     -95.11% |
| ryml_yaml_tree_file              |  243.49 |  25.54x | 2453.64% |         32.40 |       0.04x |     -96.08% |
| ryml_yaml_tree_str_file          |  405.76 |  42.55x | 4155.50% |         19.45 |       0.02x |     -97.65% |
| ryml_yaml_ievt_nosty_str_reserve |  536.27 |  56.24x | 5524.35% |         14.71 |       0.02x |     -98.22% |
| ryml_yaml_ievt_nosty_str         |  377.68 |  39.61x | 3861.05% |         20.89 |       0.03x |     -97.48% |
| ryml_yaml_ievt_nosty_ostream     |  183.97 |  19.29x | 1829.47% |         42.89 |       0.05x |     -94.82% |
| ryml_yaml_ievt_nosty_ofstream    |  172.86 |  18.13x | 1712.96% |         45.64 |       0.06x |     -94.48% |
| ryml_yaml_ievt_nosty_file        |  201.11 |  21.09x | 2009.18% |         39.23 |       0.05x |     -95.26% |
| ryml_yaml_ievt_nosty_str_file    |  366.98 |  38.49x | 3748.81% |         21.50 |       0.03x |     -97.40% |
| ryml_yaml_tree_nosty_str_reserve |  425.08 |  44.58x | 4358.11% |         18.56 |       0.02x |     -97.76% |
| ryml_yaml_tree_nosty_str         |  320.55 |  33.62x | 3261.85% |         24.61 |       0.03x |     -97.03% |
| ryml_yaml_tree_nosty_ostream     |  181.60 |  19.05x | 1804.61% |         43.45 |       0.05x |     -94.75% |
| ryml_yaml_tree_nosty_ofstream    |  167.30 |  17.55x | 1654.56% |         47.16 |       0.06x |     -94.30% |
| ryml_yaml_tree_nosty_file        |  196.60 |  20.62x | 1961.89% |         40.13 |       0.05x |     -95.15% |
| ryml_yaml_tree_nosty_str_file    |  305.04 |  31.99x | 3099.25% |         25.87 |       0.03x |     -96.87% |
| fyaml_str_reserve                |   25.77 |   2.70x |  170.27% |        306.17 |       0.37x |     -63.00% |
| fyaml_str                        |   26.02 |   2.73x |  172.84% |        303.29 |       0.37x |     -63.35% |
| fyaml_ostream                    |   23.92 |   2.51x |  150.87% |        329.85 |       0.40x |     -60.14% |
| yamlcpp_                         |    9.53 |   1.00x |    0.00% |        827.49 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```


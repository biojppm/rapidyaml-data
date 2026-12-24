## emit benchmark: colon-log

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-colon-log-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-colon-log-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: colon-log

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-colon-log-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-colon-log-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-colon-log: MB/s](./ryml-bm-emit-colon-log-all-mega_bytes_per_second.png)](./ryml-bm-emit-colon-log-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-colon-log: CPU time](./ryml-bm-emit-colon-log-all-cpu_time_ms.png)](./ryml-bm-emit-colon-log-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                          emit benchmark: colon-log                                           |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1485.00 | 182.89x | 18189.46% |          2.06 |       0.01x |     -99.45% |
| ryml_yaml_ievt_str               | 1659.82 | 204.43x | 20342.54% |          1.85 |       0.00x |     -99.51% |
| ryml_yaml_ievt_ostream           | 1532.18 | 188.71x | 18770.53% |          2.00 |       0.01x |     -99.47% |
| ryml_yaml_ievt_ofstream          | 1381.10 | 170.10x | 16909.84% |          2.22 |       0.01x |     -99.41% |
| ryml_yaml_ievt_file              | 1254.19 | 154.47x | 15346.78% |          2.44 |       0.01x |     -99.35% |
| ryml_yaml_ievt_str_file          | 1484.72 | 182.86x | 18185.95% |          2.06 |       0.01x |     -99.45% |
| ryml_yaml_tree_str_reserve       | 1902.21 | 234.28x | 23327.78% |          1.61 |       0.00x |     -99.57% |
| ryml_yaml_tree_str               | 2032.28 | 250.30x | 24929.77% |          1.51 |       0.00x |     -99.60% |
| ryml_yaml_tree_ostream           | 1503.67 | 185.19x | 18419.33% |          2.04 |       0.01x |     -99.46% |
| ryml_yaml_tree_ofstream          | 1375.85 | 169.45x | 16845.15% |          2.23 |       0.01x |     -99.41% |
| ryml_yaml_tree_file              | 1450.54 | 178.65x | 17764.96% |          2.11 |       0.01x |     -99.44% |
| ryml_yaml_tree_str_file          | 1724.03 | 212.33x | 21133.39% |          1.78 |       0.00x |     -99.53% |
| ryml_yaml_ievt_nosty_str_reserve | 1496.51 | 184.31x | 18331.17% |          2.05 |       0.01x |     -99.46% |
| ryml_yaml_ievt_nosty_str         |  608.92 |  74.99x |  7399.49% |          5.03 |       0.01x |     -98.67% |
| ryml_yaml_ievt_nosty_ostream     |  590.67 |  72.75x |  7174.71% |          5.19 |       0.01x |     -98.63% |
| ryml_yaml_ievt_nosty_ofstream    |  569.89 |  70.19x |  6918.84% |          5.38 |       0.01x |     -98.58% |
| ryml_yaml_ievt_nosty_file        |  539.02 |  66.39x |  6538.59% |          5.68 |       0.02x |     -98.49% |
| ryml_yaml_ievt_nosty_str_file    |  586.12 |  72.19x |  7118.77% |          5.23 |       0.01x |     -98.61% |
| ryml_yaml_tree_nosty_str_reserve | 1886.13 | 232.30x | 23129.75% |          1.62 |       0.00x |     -99.57% |
| ryml_yaml_tree_nosty_str         |  630.23 |  77.62x |  7661.95% |          4.86 |       0.01x |     -98.71% |
| ryml_yaml_tree_nosty_ostream     |  584.13 |  71.94x |  7094.24% |          5.24 |       0.01x |     -98.61% |
| ryml_yaml_tree_nosty_ofstream    |  556.17 |  68.50x |  6749.83% |          5.51 |       0.01x |     -98.54% |
| ryml_yaml_tree_nosty_file        |  560.69 |  69.06x |  6805.55% |          5.46 |       0.01x |     -98.55% |
| ryml_yaml_tree_nosty_str_file    |  597.58 |  73.60x |  7259.92% |          5.13 |       0.01x |     -98.64% |
| fyaml_str_reserve                |   41.98 |   5.17x |   416.98% |         72.98 |       0.19x |     -80.66% |
| fyaml_str                        |   41.69 |   5.13x |   413.47% |         73.48 |       0.19x |     -80.52% |
| fyaml_ostream                    |   39.55 |   4.87x |   387.07% |         77.46 |       0.21x |     -79.47% |
| yamlcpp_                         |    8.12 |   1.00x |     0.00% |        377.31 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


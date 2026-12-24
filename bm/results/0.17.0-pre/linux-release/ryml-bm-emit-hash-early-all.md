## emit benchmark: hash-early

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-hash-early-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-hash-early-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: hash-early

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-hash-early-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-hash-early-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-hash-early: MB/s](./ryml-bm-emit-hash-early-all-mega_bytes_per_second.png)](./ryml-bm-emit-hash-early-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-hash-early: CPU time](./ryml-bm-emit-hash-early-all-cpu_time_ms.png)](./ryml-bm-emit-hash-early-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                          emit benchmark: hash-early                                          |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  960.71 | 122.14x | 12113.54% |          0.62 |       0.01x |     -99.18% |
| ryml_yaml_ievt_str               | 1022.00 | 129.93x | 12892.67% |          0.59 |       0.01x |     -99.23% |
| ryml_yaml_ievt_ostream           |  805.61 | 102.42x | 10141.76% |          0.74 |       0.01x |     -99.02% |
| ryml_yaml_ievt_ofstream          |  709.35 |  90.18x |  8918.02% |          0.84 |       0.01x |     -98.89% |
| ryml_yaml_ievt_file              |  709.95 |  90.26x |  8925.63% |          0.84 |       0.01x |     -98.89% |
| ryml_yaml_ievt_str_file          |  964.74 | 122.65x | 12164.71% |          0.62 |       0.01x |     -99.18% |
| ryml_yaml_tree_str_reserve       | 1204.30 | 153.10x | 15210.32% |          0.50 |       0.01x |     -99.35% |
| ryml_yaml_tree_str               | 1249.74 | 158.88x | 15787.95% |          0.48 |       0.01x |     -99.37% |
| ryml_yaml_tree_ostream           |  852.20 | 108.34x | 10734.03% |          0.70 |       0.01x |     -99.08% |
| ryml_yaml_tree_ofstream          |  761.32 |  96.79x |  9578.73% |          0.79 |       0.01x |     -98.97% |
| ryml_yaml_tree_file              |  816.93 | 103.86x | 10285.65% |          0.73 |       0.01x |     -99.04% |
| ryml_yaml_tree_str_file          | 1150.69 | 146.29x | 14528.69% |          0.52 |       0.01x |     -99.32% |
| ryml_yaml_ievt_nosty_str_reserve |  961.74 | 122.27x | 12126.59% |          0.62 |       0.01x |     -99.18% |
| ryml_yaml_ievt_nosty_str         |  406.48 |  51.68x |  5067.65% |          1.47 |       0.02x |     -98.06% |
| ryml_yaml_ievt_nosty_ostream     |  356.24 |  45.29x |  4428.86% |          1.68 |       0.02x |     -97.79% |
| ryml_yaml_ievt_nosty_ofstream    |  339.52 |  43.16x |  4216.34% |          1.76 |       0.02x |     -97.68% |
| ryml_yaml_ievt_nosty_file        |  334.25 |  42.49x |  4149.30% |          1.79 |       0.02x |     -97.65% |
| ryml_yaml_ievt_nosty_str_file    |  395.93 |  50.34x |  4933.52% |          1.51 |       0.02x |     -98.01% |
| ryml_yaml_tree_nosty_str_reserve | 1195.26 | 151.95x | 15095.35% |          0.50 |       0.01x |     -99.34% |
| ryml_yaml_tree_nosty_str         |  438.52 |  55.75x |  5474.94% |          1.37 |       0.02x |     -98.21% |
| ryml_yaml_tree_nosty_ostream     |  382.77 |  48.66x |  4766.18% |          1.57 |       0.02x |     -97.95% |
| ryml_yaml_tree_nosty_ofstream    |  360.62 |  45.85x |  4484.51% |          1.66 |       0.02x |     -97.82% |
| ryml_yaml_tree_nosty_file        |  361.16 |  45.91x |  4491.42% |          1.66 |       0.02x |     -97.82% |
| ryml_yaml_tree_nosty_str_file    |  424.85 |  54.01x |  5301.11% |          1.41 |       0.02x |     -98.15% |
| fyaml_str_reserve                |   44.30 |   5.63x |   463.25% |         13.52 |       0.18x |     -82.25% |
| fyaml_str                        |   44.57 |   5.67x |   466.66% |         13.44 |       0.18x |     -82.35% |
| fyaml_ostream                    |   43.18 |   5.49x |   449.00% |         13.87 |       0.18x |     -81.79% |
| yamlcpp_                         |    7.87 |   1.00x |     0.00% |         76.16 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


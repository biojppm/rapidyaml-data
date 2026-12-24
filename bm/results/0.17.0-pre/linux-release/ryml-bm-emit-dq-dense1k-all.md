## emit benchmark: dq-dense1k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dq-dense1k-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dq-dense1k-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dq-dense1k

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dq-dense1k-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dq-dense1k-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-dense1k: MB/s](./ryml-bm-emit-dq-dense1k-all-mega_bytes_per_second.png)](./ryml-bm-emit-dq-dense1k-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-dense1k: CPU time](./ryml-bm-emit-dq-dense1k-all-cpu_time_ms.png)](./ryml-bm-emit-dq-dense1k-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                          emit benchmark: dq-dense1k                                         |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  511.84 |   3.35x |  234.89% |          2.41 |       0.30x |     -70.14% |
| ryml_yaml_ievt_str               |  533.73 |   3.49x |  249.21% |          2.31 |       0.29x |     -71.36% |
| ryml_yaml_ievt_ostream           |  208.33 |   1.36x |   36.30% |          5.92 |       0.73x |     -26.63% |
| ryml_yaml_ievt_ofstream          |  206.16 |   1.35x |   34.89% |          5.99 |       0.74x |     -25.86% |
| ryml_yaml_ievt_file              |  336.58 |   2.20x |  120.22% |          3.67 |       0.45x |     -54.59% |
| ryml_yaml_ievt_str_file          |  511.65 |   3.35x |  234.76% |          2.41 |       0.30x |     -70.13% |
| ryml_yaml_tree_str_reserve       |  520.68 |   3.41x |  240.67% |          2.37 |       0.29x |     -70.65% |
| ryml_yaml_tree_str               |  530.21 |   3.47x |  246.91% |          2.33 |       0.29x |     -71.17% |
| ryml_yaml_tree_ostream           |  208.21 |   1.36x |   36.23% |          5.93 |       0.73x |     -26.59% |
| ryml_yaml_tree_ofstream          |  207.15 |   1.36x |   35.53% |          5.96 |       0.74x |     -26.22% |
| ryml_yaml_tree_file              |  335.52 |   2.20x |  119.52% |          3.68 |       0.46x |     -54.45% |
| ryml_yaml_tree_str_file          |  506.87 |   3.32x |  231.64% |          2.43 |       0.30x |     -69.85% |
| ryml_yaml_ievt_nosty_str_reserve |  508.23 |   3.33x |  232.53% |          2.43 |       0.30x |     -69.93% |
| ryml_yaml_ievt_nosty_str         | 1916.73 |  12.54x | 1154.08% |          0.64 |       0.08x |     -92.03% |
| ryml_yaml_ievt_nosty_ostream     | 1490.29 |   9.75x |  875.07% |          0.83 |       0.10x |     -89.74% |
| ryml_yaml_ievt_nosty_ofstream    | 1416.14 |   9.27x |  826.55% |          0.87 |       0.11x |     -89.21% |
| ryml_yaml_ievt_nosty_file        | 1423.46 |   9.31x |  831.35% |          0.87 |       0.11x |     -89.26% |
| ryml_yaml_ievt_nosty_str_file    | 1804.21 |  11.80x | 1080.46% |          0.68 |       0.08x |     -91.53% |
| ryml_yaml_tree_nosty_str_reserve |  521.15 |   3.41x |  240.98% |          2.37 |       0.29x |     -70.67% |
| ryml_yaml_tree_nosty_str         | 1597.41 |  10.45x |  945.15% |          0.77 |       0.10x |     -90.43% |
| ryml_yaml_tree_nosty_ostream     | 1821.66 |  11.92x | 1091.88% |          0.68 |       0.08x |     -91.61% |
| ryml_yaml_tree_nosty_ofstream    | 1708.29 |  11.18x | 1017.70% |          0.72 |       0.09x |     -91.05% |
| ryml_yaml_tree_nosty_file        | 1717.23 |  11.24x | 1023.55% |          0.72 |       0.09x |     -91.10% |
| ryml_yaml_tree_nosty_str_file    | 1514.49 |   9.91x |  890.90% |          0.81 |       0.10x |     -89.91% |
| fyaml_str_reserve                |   48.09 |   0.31x |  -68.54% |         25.66 |       3.18x |     217.83% |
| fyaml_str                        |   48.37 |   0.32x |  -68.35% |         25.51 |       3.16x |     215.96% |
| fyaml_ostream                    |   47.96 |   0.31x |  -68.62% |         25.73 |       3.19x |     218.65% |
| yamlcpp_                         |  152.84 |   1.00x |    0.00% |          8.07 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```


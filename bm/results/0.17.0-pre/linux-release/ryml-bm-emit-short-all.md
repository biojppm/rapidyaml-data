## emit benchmark: short

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-short-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-short-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: short

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-short-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-short-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-short: MB/s](./ryml-bm-emit-short-all-mega_bytes_per_second.png)](./ryml-bm-emit-short-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-short: CPU time](./ryml-bm-emit-short-all-cpu_time_ms.png)](./ryml-bm-emit-short-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                            emit benchmark: short                                            |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  403.38 |  61.29x | 6028.85% |          0.79 |       0.02x |     -98.37% |
| ryml_yaml_ievt_str               |  408.47 |  62.06x | 6106.24% |          0.78 |       0.02x |     -98.39% |
| ryml_yaml_ievt_ostream           |  271.17 |  41.20x | 4020.03% |          1.17 |       0.02x |     -97.57% |
| ryml_yaml_ievt_ofstream          |  241.77 |  36.73x | 3573.43% |          1.32 |       0.03x |     -97.28% |
| ryml_yaml_ievt_file              |  267.68 |  40.67x | 3967.06% |          1.19 |       0.02x |     -97.54% |
| ryml_yaml_ievt_str_file          |  396.98 |  60.32x | 5931.66% |          0.80 |       0.02x |     -98.34% |
| ryml_yaml_tree_str_reserve       |  458.99 |  69.74x | 6873.73% |          0.69 |       0.01x |     -98.57% |
| ryml_yaml_tree_str               |  465.92 |  70.79x | 6979.03% |          0.68 |       0.01x |     -98.59% |
| ryml_yaml_tree_ostream           |  295.92 |  44.96x | 4396.07% |          1.08 |       0.02x |     -97.78% |
| ryml_yaml_tree_ofstream          |  264.37 |  40.17x | 3916.77% |          1.20 |       0.02x |     -97.51% |
| ryml_yaml_tree_file              |  293.00 |  44.52x | 4351.78% |          1.09 |       0.02x |     -97.75% |
| ryml_yaml_tree_str_file          |  448.77 |  68.18x | 6718.44% |          0.71 |       0.01x |     -98.53% |
| ryml_yaml_ievt_nosty_str_reserve |  403.05 |  61.24x | 6023.75% |          0.79 |       0.02x |     -98.37% |
| ryml_yaml_ievt_nosty_str         |  237.36 |  36.06x | 3506.33% |          1.34 |       0.03x |     -97.23% |
| ryml_yaml_ievt_nosty_ostream     |  182.81 |  27.78x | 2677.54% |          1.74 |       0.04x |     -96.40% |
| ryml_yaml_ievt_nosty_ofstream    |  167.44 |  25.44x | 2444.09% |          1.90 |       0.04x |     -96.07% |
| ryml_yaml_ievt_nosty_file        |  179.36 |  27.25x | 2625.07% |          1.78 |       0.04x |     -96.33% |
| ryml_yaml_ievt_nosty_str_file    |  234.06 |  35.56x | 3456.21% |          1.36 |       0.03x |     -97.19% |
| ryml_yaml_tree_nosty_str_reserve |  458.51 |  69.66x | 6866.42% |          0.69 |       0.01x |     -98.56% |
| ryml_yaml_tree_nosty_str         |  261.32 |  39.70x | 3870.49% |          1.22 |       0.03x |     -97.48% |
| ryml_yaml_tree_nosty_ostream     |  194.94 |  29.62x | 2861.80% |          1.63 |       0.03x |     -96.62% |
| ryml_yaml_tree_nosty_ofstream    |  168.79 |  25.65x | 2464.51% |          1.89 |       0.04x |     -96.10% |
| ryml_yaml_tree_nosty_file        |  195.40 |  29.69x | 2868.88% |          1.63 |       0.03x |     -96.63% |
| ryml_yaml_tree_nosty_str_file    |  260.73 |  39.61x | 3861.42% |          1.22 |       0.03x |     -97.48% |
| fyaml_str_reserve                |   35.73 |   5.43x |  442.88% |          8.91 |       0.18x |     -81.58% |
| fyaml_str                        |   36.83 |   5.60x |  459.54% |          8.65 |       0.18x |     -82.13% |
| fyaml_ostream                    |   34.50 |   5.24x |  424.22% |          9.23 |       0.19x |     -80.92% |
| yamlcpp_                         |    6.58 |   1.00x |    0.00% |         48.39 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```


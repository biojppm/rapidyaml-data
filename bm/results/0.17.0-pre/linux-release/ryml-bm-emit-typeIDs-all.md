## emit benchmark: typeIDs

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-typeIDs-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-typeIDs-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: typeIDs

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-typeIDs-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-typeIDs-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-typeIDs: MB/s](./ryml-bm-emit-typeIDs-all-mega_bytes_per_second.png)](./ryml-bm-emit-typeIDs-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-typeIDs: CPU time](./ryml-bm-emit-typeIDs-all-cpu_time_ms.png)](./ryml-bm-emit-typeIDs-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                           emit benchmark: typeIDs                                            |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1118.90 |  99.39x |  9839.19% |         70.92 |       0.01x |     -98.99% |
| ryml_yaml_ievt_str               | 1208.55 | 107.36x | 10635.57% |         65.66 |       0.01x |     -99.07% |
| ryml_yaml_ievt_ostream           |  664.17 |  59.00x |  5799.86% |        119.48 |       0.02x |     -98.31% |
| ryml_yaml_ievt_ofstream          |  662.53 |  58.85x |  5785.23% |        119.78 |       0.02x |     -98.30% |
| ryml_yaml_ievt_file              |  737.15 |  65.48x |  6448.13% |        107.65 |       0.02x |     -98.47% |
| ryml_yaml_ievt_str_file          | 1033.28 |  91.79x |  9078.62% |         76.80 |       0.01x |     -98.91% |
| ryml_yaml_tree_str_reserve       | 1127.52 | 100.16x |  9915.77% |         70.38 |       0.01x |     -99.00% |
| ryml_yaml_tree_str               | 1062.41 |  94.37x |  9337.39% |         74.70 |       0.01x |     -98.94% |
| ryml_yaml_tree_ostream           |  733.66 |  65.17x |  6417.12% |        108.17 |       0.02x |     -98.47% |
| ryml_yaml_tree_ofstream          |  763.49 |  67.82x |  6682.08% |        103.94 |       0.01x |     -98.53% |
| ryml_yaml_tree_file              |  829.84 |  73.72x |  7271.51% |         95.63 |       0.01x |     -98.64% |
| ryml_yaml_tree_str_file          |  915.34 |  81.31x |  8030.96% |         86.70 |       0.01x |     -98.77% |
| ryml_yaml_ievt_nosty_str_reserve | 1113.48 |  98.91x |  9791.05% |         71.27 |       0.01x |     -98.99% |
| ryml_yaml_ievt_nosty_str         |  719.70 |  63.93x |  6293.13% |        110.26 |       0.02x |     -98.44% |
| ryml_yaml_ievt_nosty_ostream     |  492.81 |  43.78x |  4277.62% |        161.03 |       0.02x |     -97.72% |
| ryml_yaml_ievt_nosty_ofstream    |  497.47 |  44.19x |  4319.04% |        159.52 |       0.02x |     -97.74% |
| ryml_yaml_ievt_nosty_file        |  524.08 |  46.55x |  4555.41% |        151.42 |       0.02x |     -97.85% |
| ryml_yaml_ievt_nosty_str_file    |  651.85 |  57.90x |  5690.36% |        121.74 |       0.02x |     -98.27% |
| ryml_yaml_tree_nosty_str_reserve | 1124.27 |  99.87x |  9886.91% |         70.59 |       0.01x |     -99.00% |
| ryml_yaml_tree_nosty_str         |  625.75 |  55.59x |  5458.52% |        126.82 |       0.02x |     -98.20% |
| ryml_yaml_tree_nosty_ostream     |  455.44 |  40.46x |  3945.66% |        174.24 |       0.02x |     -97.53% |
| ryml_yaml_tree_nosty_ofstream    |  547.12 |  48.60x |  4760.06% |        145.04 |       0.02x |     -97.94% |
| ryml_yaml_tree_nosty_file        |  572.45 |  50.85x |  4985.12% |        138.63 |       0.02x |     -98.03% |
| ryml_yaml_tree_nosty_str_file    |  551.00 |  48.95x |  4794.53% |        144.02 |       0.02x |     -97.96% |
| fyaml_str_reserve                |   23.51 |   2.09x |   108.83% |       3375.53 |       0.48x |     -52.12% |
| fyaml_str                        |   23.76 |   2.11x |   111.09% |       3339.50 |       0.47x |     -52.63% |
| fyaml_ostream                    |   23.26 |   2.07x |   106.59% |       3412.20 |       0.48x |     -51.59% |
| yamlcpp_                         |   11.26 |   1.00x |     0.00% |       7049.27 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


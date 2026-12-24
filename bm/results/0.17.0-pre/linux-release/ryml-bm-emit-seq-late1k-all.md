## emit benchmark: seq-late1k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-seq-late1k-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-seq-late1k-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: seq-late1k

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-seq-late1k-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-late1k-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-late1k: MB/s](./ryml-bm-emit-seq-late1k-all-mega_bytes_per_second.png)](./ryml-bm-emit-seq-late1k-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-late1k: CPU time](./ryml-bm-emit-seq-late1k-all-cpu_time_ms.png)](./ryml-bm-emit-seq-late1k-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                          emit benchmark: seq-late1k                                          |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1794.06 | 214.95x | 21395.35% |          0.46 |       0.00x |     -99.53% |
| ryml_yaml_ievt_str               | 2049.09 | 245.51x | 24451.03% |          0.40 |       0.00x |     -99.59% |
| ryml_yaml_ievt_ostream           | 2277.66 | 272.90x | 27189.51% |          0.36 |       0.00x |     -99.63% |
| ryml_yaml_ievt_ofstream          | 1992.44 | 238.72x | 23772.28% |          0.41 |       0.00x |     -99.58% |
| ryml_yaml_ievt_file              | 1602.11 | 191.96x | 19095.58% |          0.51 |       0.01x |     -99.48% |
| ryml_yaml_ievt_str_file          | 1806.88 | 216.49x | 21548.94% |          0.45 |       0.00x |     -99.54% |
| ryml_yaml_tree_str_reserve       | 2455.86 | 294.25x | 29324.61% |          0.33 |       0.00x |     -99.66% |
| ryml_yaml_tree_str               | 2686.45 | 321.87x | 32087.47% |          0.31 |       0.00x |     -99.69% |
| ryml_yaml_tree_ostream           | 2220.84 | 266.09x | 26508.80% |          0.37 |       0.00x |     -99.62% |
| ryml_yaml_tree_ofstream          | 1986.42 | 238.00x | 23700.05% |          0.41 |       0.00x |     -99.58% |
| ryml_yaml_tree_file              | 1977.18 | 236.89x | 23589.45% |          0.42 |       0.00x |     -99.58% |
| ryml_yaml_tree_str_file          | 2272.24 | 272.25x | 27124.60% |          0.36 |       0.00x |     -99.63% |
| ryml_yaml_ievt_nosty_str_reserve | 1787.40 | 214.16x | 21315.55% |          0.46 |       0.00x |     -99.53% |
| ryml_yaml_ievt_nosty_str         | 1266.41 | 151.73x | 15073.41% |          0.65 |       0.01x |     -99.34% |
| ryml_yaml_ievt_nosty_ostream     | 1335.94 | 160.06x | 15906.39% |          0.62 |       0.01x |     -99.38% |
| ryml_yaml_ievt_nosty_ofstream    | 1242.80 | 148.90x | 14790.48% |          0.66 |       0.01x |     -99.33% |
| ryml_yaml_ievt_nosty_file        | 1076.87 | 129.02x | 12802.36% |          0.76 |       0.01x |     -99.22% |
| ryml_yaml_ievt_nosty_str_file    | 1172.35 | 140.46x | 13946.35% |          0.70 |       0.01x |     -99.29% |
| ryml_yaml_tree_nosty_str_reserve | 2447.17 | 293.20x | 29220.49% |          0.34 |       0.00x |     -99.66% |
| ryml_yaml_tree_nosty_str         | 1467.53 | 175.83x | 17483.08% |          0.56 |       0.01x |     -99.43% |
| ryml_yaml_tree_nosty_ostream     | 1327.41 | 159.04x | 15804.29% |          0.62 |       0.01x |     -99.37% |
| ryml_yaml_tree_nosty_ofstream    | 1238.06 | 148.34x | 14733.71% |          0.66 |       0.01x |     -99.33% |
| ryml_yaml_tree_nosty_file        | 1225.91 | 146.88x | 14588.08% |          0.67 |       0.01x |     -99.32% |
| ryml_yaml_tree_nosty_str_file    | 1338.45 | 160.37x | 15936.56% |          0.61 |       0.01x |     -99.38% |
| fyaml_str_reserve                |   45.37 |   5.44x |   443.59% |         18.11 |       0.18x |     -81.60% |
| fyaml_str                        |   45.32 |   5.43x |   443.00% |         18.13 |       0.18x |     -81.58% |
| fyaml_ostream                    |   45.32 |   5.43x |   442.97% |         18.13 |       0.18x |     -81.58% |
| yamlcpp_                         |    8.35 |   1.00x |     0.00% |         98.44 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


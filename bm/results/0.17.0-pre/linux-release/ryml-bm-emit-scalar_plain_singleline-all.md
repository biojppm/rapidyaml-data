## emit benchmark: scalar_plain_singleline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-scalar_plain_singleline-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-scalar_plain_singleline-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: scalar_plain_singleline

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-scalar_plain_singleline-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-scalar_plain_singleline-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_plain_singleline: MB/s](./ryml-bm-emit-scalar_plain_singleline-all-mega_bytes_per_second.png)](./ryml-bm-emit-scalar_plain_singleline-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_plain_singleline: CPU time](./ryml-bm-emit-scalar_plain_singleline-all-cpu_time_ms.png)](./ryml-bm-emit-scalar_plain_singleline-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                   emit benchmark: scalar_plain_singleline                                    |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1053.02 | 125.33x | 12433.25% |          0.00 |       0.01x |     -99.20% |
| ryml_yaml_ievt_str               | 1064.20 | 126.66x | 12566.34% |          0.00 |       0.01x |     -99.21% |
| ryml_yaml_ievt_ostream           |  794.86 |  94.61x |  9360.50% |          0.01 |       0.01x |     -98.94% |
| ryml_yaml_ievt_ofstream          |  665.00 |  79.15x |  7814.88% |          0.01 |       0.01x |     -98.74% |
| ryml_yaml_ievt_file              |  669.99 |  79.74x |  7874.28% |          0.01 |       0.01x |     -98.75% |
| ryml_yaml_ievt_str_file          |  889.43 | 105.86x | 10486.16% |          0.01 |       0.01x |     -99.06% |
| ryml_yaml_tree_str_reserve       | 1298.85 | 154.59x | 15359.17% |          0.00 |       0.01x |     -99.35% |
| ryml_yaml_tree_str               | 1310.62 | 155.99x | 15499.24% |          0.00 |       0.01x |     -99.36% |
| ryml_yaml_tree_ostream           |  831.96 |  99.02x |  9802.16% |          0.01 |       0.01x |     -98.99% |
| ryml_yaml_tree_ofstream          |  701.45 |  83.49x |  8248.71% |          0.01 |       0.01x |     -98.80% |
| ryml_yaml_tree_file              |  770.98 |  91.76x |  9076.34% |          0.01 |       0.01x |     -98.91% |
| ryml_yaml_tree_str_file          | 1059.01 | 126.05x | 12504.51% |          0.00 |       0.01x |     -99.21% |
| ryml_yaml_ievt_nosty_str_reserve | 1053.72 | 125.42x | 12441.57% |          0.00 |       0.01x |     -99.20% |
| ryml_yaml_ievt_nosty_str         |  628.39 |  74.79x |  7379.24% |          0.01 |       0.01x |     -98.66% |
| ryml_yaml_ievt_nosty_ostream     |  518.37 |  61.70x |  6069.66% |          0.01 |       0.02x |     -98.38% |
| ryml_yaml_ievt_nosty_ofstream    |  465.91 |  55.45x |  5445.34% |          0.01 |       0.02x |     -98.20% |
| ryml_yaml_ievt_nosty_file        |  452.13 |  53.81x |  5281.35% |          0.01 |       0.02x |     -98.14% |
| ryml_yaml_ievt_nosty_str_file    |  557.64 |  66.37x |  6537.14% |          0.01 |       0.02x |     -98.49% |
| ryml_yaml_tree_nosty_str_reserve | 1299.37 | 154.65x | 15365.35% |          0.00 |       0.01x |     -99.35% |
| ryml_yaml_tree_nosty_str         |  737.38 |  87.76x |  8676.41% |          0.01 |       0.01x |     -98.86% |
| ryml_yaml_tree_nosty_ostream     |  549.39 |  65.39x |  6438.94% |          0.01 |       0.02x |     -98.47% |
| ryml_yaml_tree_nosty_ofstream    |  487.93 |  58.07x |  5707.39% |          0.01 |       0.02x |     -98.28% |
| ryml_yaml_tree_nosty_file        |  508.37 |  60.51x |  5950.70% |          0.01 |       0.02x |     -98.35% |
| ryml_yaml_tree_nosty_str_file    |  640.62 |  76.25x |  7524.82% |          0.01 |       0.01x |     -98.69% |
| fyaml_str_reserve                |   49.01 |   5.83x |   483.32% |          0.10 |       0.17x |     -82.86% |
| fyaml_str                        |   49.05 |   5.84x |   483.76% |          0.10 |       0.17x |     -82.87% |
| fyaml_ostream                    |   47.95 |   5.71x |   470.76% |          0.10 |       0.18x |     -82.48% |
| yamlcpp_                         |    8.40 |   1.00x |     0.00% |          0.56 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


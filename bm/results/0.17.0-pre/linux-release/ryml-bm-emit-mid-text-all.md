## emit benchmark: mid-text

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-mid-text-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-mid-text-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: mid-text

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-mid-text-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-mid-text-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-mid-text: MB/s](./ryml-bm-emit-mid-text-all-mega_bytes_per_second.png)](./ryml-bm-emit-mid-text-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-mid-text: CPU time](./ryml-bm-emit-mid-text-all-cpu_time_ms.png)](./ryml-bm-emit-mid-text-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                           emit benchmark: mid-text                                           |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  670.51 |  90.75x |  8974.74% |          0.95 |       0.01x |     -98.90% |
| ryml_yaml_ievt_str               |  702.23 |  95.04x |  9403.97% |          0.91 |       0.01x |     -98.95% |
| ryml_yaml_ievt_ostream           |  493.51 |  66.79x |  6579.11% |          1.30 |       0.01x |     -98.50% |
| ryml_yaml_ievt_ofstream          |  439.24 |  59.45x |  5844.69% |          1.46 |       0.02x |     -98.32% |
| ryml_yaml_ievt_file              |  464.51 |  62.87x |  6186.70% |          1.38 |       0.02x |     -98.41% |
| ryml_yaml_ievt_str_file          |  666.93 |  90.26x |  8926.29% |          0.96 |       0.01x |     -98.89% |
| ryml_yaml_tree_str_reserve       |  800.17 | 108.29x | 10729.48% |          0.80 |       0.01x |     -99.08% |
| ryml_yaml_tree_str               |  819.21 | 110.87x | 10987.25% |          0.78 |       0.01x |     -99.10% |
| ryml_yaml_tree_ostream           |  542.42 |  73.41x |  7241.19% |          1.18 |       0.01x |     -98.64% |
| ryml_yaml_tree_ofstream          |  481.64 |  65.19x |  6418.58% |          1.33 |       0.02x |     -98.47% |
| ryml_yaml_tree_file              |  523.89 |  70.90x |  6990.39% |          1.22 |       0.01x |     -98.59% |
| ryml_yaml_tree_str_file          |  768.07 | 103.95x | 10295.05% |          0.83 |       0.01x |     -99.04% |
| ryml_yaml_ievt_nosty_str_reserve |  667.10 |  90.29x |  8928.53% |          0.96 |       0.01x |     -98.89% |
| ryml_yaml_ievt_nosty_str         |  384.09 |  51.98x |  5098.31% |          1.66 |       0.02x |     -98.08% |
| ryml_yaml_ievt_nosty_ostream     |  312.17 |  42.25x |  4124.93% |          2.05 |       0.02x |     -97.63% |
| ryml_yaml_ievt_nosty_ofstream    |  289.60 |  39.20x |  3819.50% |          2.21 |       0.03x |     -97.45% |
| ryml_yaml_ievt_nosty_file        |  291.93 |  39.51x |  3851.04% |          2.19 |       0.03x |     -97.47% |
| ryml_yaml_ievt_nosty_str_file    |  372.87 |  50.46x |  4946.45% |          1.71 |       0.02x |     -98.02% |
| ryml_yaml_tree_nosty_str_reserve |  798.05 | 108.01x | 10700.82% |          0.80 |       0.01x |     -99.07% |
| ryml_yaml_tree_nosty_str         |  425.42 |  57.58x |  5657.59% |          1.50 |       0.02x |     -98.26% |
| ryml_yaml_tree_nosty_ostream     |  341.23 |  46.18x |  4518.19% |          1.87 |       0.02x |     -97.83% |
| ryml_yaml_tree_nosty_ofstream    |  312.75 |  42.33x |  4132.81% |          2.04 |       0.02x |     -97.64% |
| ryml_yaml_tree_nosty_file        |  324.41 |  43.91x |  4290.59% |          1.97 |       0.02x |     -97.72% |
| ryml_yaml_tree_nosty_str_file    |  410.27 |  55.53x |  5452.57% |          1.56 |       0.02x |     -98.20% |
| fyaml_str_reserve                |   41.70 |   5.64x |   464.38% |         15.33 |       0.18x |     -82.28% |
| fyaml_str                        |   41.32 |   5.59x |   459.29% |         15.47 |       0.18x |     -82.12% |
| fyaml_ostream                    |   40.07 |   5.42x |   442.32% |         15.95 |       0.18x |     -81.56% |
| yamlcpp_                         |    7.39 |   1.00x |     0.00% |         86.52 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


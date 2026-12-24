## emit benchmark: syn-c0

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-syn-c0-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-syn-c0-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: syn-c0

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-syn-c0-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-syn-c0-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-syn-c0: MB/s](./ryml-bm-emit-syn-c0-all-mega_bytes_per_second.png)](./ryml-bm-emit-syn-c0-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-syn-c0: CPU time](./ryml-bm-emit-syn-c0-all-cpu_time_ms.png)](./ryml-bm-emit-syn-c0-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                            emit benchmark: syn-c0                                           |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  423.12 |  23.87x | 2287.09% |          2.25 |       0.04x |     -95.81% |
| ryml_yaml_ievt_str               |  439.62 |  24.80x | 2380.18% |          2.16 |       0.04x |     -95.97% |
| ryml_yaml_ievt_ostream           |  303.89 |  17.14x | 1614.43% |          3.13 |       0.06x |     -94.17% |
| ryml_yaml_ievt_ofstream          |  266.83 |  15.05x | 1405.36% |          3.56 |       0.07x |     -93.36% |
| ryml_yaml_ievt_file              |  314.60 |  17.75x | 1674.86% |          3.02 |       0.06x |     -94.37% |
| ryml_yaml_ievt_str_file          |  427.37 |  24.11x | 2311.03% |          2.22 |       0.04x |     -95.85% |
| ryml_yaml_tree_str_reserve       |  440.63 |  24.86x | 2385.84% |          2.16 |       0.04x |     -95.98% |
| ryml_yaml_tree_str               |  446.85 |  25.21x | 2420.93% |          2.13 |       0.04x |     -96.03% |
| ryml_yaml_tree_ostream           |  327.72 |  18.49x | 1748.88% |          2.90 |       0.05x |     -94.59% |
| ryml_yaml_tree_ofstream          |  306.60 |  17.30x | 1629.74% |          3.10 |       0.06x |     -94.22% |
| ryml_yaml_tree_file              |  328.63 |  18.54x | 1753.99% |          2.89 |       0.05x |     -94.61% |
| ryml_yaml_tree_str_file          |  436.81 |  24.64x | 2364.32% |          2.17 |       0.04x |     -95.94% |
| ryml_yaml_ievt_nosty_str_reserve |  426.46 |  24.06x | 2305.94% |          2.23 |       0.04x |     -95.84% |
| ryml_yaml_ievt_nosty_str         |  325.37 |  18.36x | 1735.60% |          2.92 |       0.05x |     -94.55% |
| ryml_yaml_ievt_nosty_ostream     |  265.27 |  14.97x | 1396.55% |          3.58 |       0.07x |     -93.32% |
| ryml_yaml_ievt_nosty_ofstream    |  252.91 |  14.27x | 1326.81% |          3.76 |       0.07x |     -92.99% |
| ryml_yaml_ievt_nosty_file        |  265.91 |  15.00x | 1400.19% |          3.57 |       0.07x |     -93.33% |
| ryml_yaml_ievt_nosty_str_file    |  317.05 |  17.89x | 1688.67% |          3.00 |       0.06x |     -94.41% |
| ryml_yaml_tree_nosty_str_reserve |  432.67 |  24.41x | 2340.96% |          2.20 |       0.04x |     -95.90% |
| ryml_yaml_tree_nosty_str         |  334.71 |  18.88x | 1788.31% |          2.84 |       0.05x |     -94.70% |
| ryml_yaml_tree_nosty_ostream     |  273.19 |  15.41x | 1441.24% |          3.48 |       0.06x |     -93.51% |
| ryml_yaml_tree_nosty_ofstream    |  259.96 |  14.67x | 1366.61% |          3.65 |       0.07x |     -93.18% |
| ryml_yaml_tree_nosty_file        |  277.63 |  15.66x | 1466.27% |          3.42 |       0.06x |     -93.62% |
| ryml_yaml_tree_nosty_str_file    |  326.79 |  18.44x | 1743.62% |          2.91 |       0.05x |     -94.58% |
| fyaml_str_reserve                |   36.57 |   2.06x |  106.33% |         25.98 |       0.48x |     -51.53% |
| fyaml_str                        |   35.83 |   2.02x |  102.15% |         26.51 |       0.49x |     -50.53% |
| fyaml_ostream                    |   35.43 |   2.00x |   99.86% |         26.82 |       0.50x |     -49.97% |
| yamlcpp_                         |   17.73 |   1.00x |    0.00% |         53.60 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```


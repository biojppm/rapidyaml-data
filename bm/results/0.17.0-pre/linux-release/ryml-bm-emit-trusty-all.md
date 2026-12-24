## emit benchmark: trusty

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-trusty-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-trusty-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: trusty

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-trusty-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-trusty-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-trusty: MB/s](./ryml-bm-emit-trusty-all-mega_bytes_per_second.png)](./ryml-bm-emit-trusty-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-trusty: CPU time](./ryml-bm-emit-trusty-all-cpu_time_ms.png)](./ryml-bm-emit-trusty-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                            emit benchmark: trusty                                           |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  717.70 |  53.73x | 5273.32% |          0.08 |       0.02x |     -98.14% |
| ryml_yaml_ievt_str               |  757.90 |  56.74x | 5574.28% |          0.08 |       0.02x |     -98.24% |
| ryml_yaml_ievt_ostream           |  416.90 |  31.21x | 3021.23% |          0.14 |       0.03x |     -96.80% |
| ryml_yaml_ievt_ofstream          |  377.89 |  28.29x | 2729.21% |          0.16 |       0.04x |     -96.47% |
| ryml_yaml_ievt_file              |  438.26 |  32.81x | 3181.14% |          0.14 |       0.03x |     -96.95% |
| ryml_yaml_ievt_str_file          |  737.30 |  55.20x | 5420.01% |          0.08 |       0.02x |     -98.19% |
| ryml_yaml_tree_str_reserve       |  828.37 |  62.02x | 6101.82% |          0.07 |       0.02x |     -98.39% |
| ryml_yaml_tree_str               |  852.99 |  63.86x | 6286.15% |          0.07 |       0.02x |     -98.43% |
| ryml_yaml_tree_ostream           |  422.68 |  31.65x | 3064.55% |          0.14 |       0.03x |     -96.84% |
| ryml_yaml_tree_ofstream          |  387.94 |  29.04x | 2804.40% |          0.15 |       0.03x |     -96.56% |
| ryml_yaml_tree_file              |  456.27 |  34.16x | 3316.04% |          0.13 |       0.03x |     -97.07% |
| ryml_yaml_tree_str_file          |  800.22 |  59.91x | 5891.12% |          0.07 |       0.02x |     -98.33% |
| ryml_yaml_ievt_nosty_str_reserve |  711.25 |  53.25x | 5225.02% |          0.08 |       0.02x |     -98.12% |
| ryml_yaml_ievt_nosty_str         |  476.57 |  35.68x | 3467.99% |          0.12 |       0.03x |     -97.20% |
| ryml_yaml_ievt_nosty_ostream     |  314.24 |  23.53x | 2252.66% |          0.19 |       0.04x |     -95.75% |
| ryml_yaml_ievt_nosty_ofstream    |  295.10 |  22.09x | 2109.36% |          0.20 |       0.05x |     -95.47% |
| ryml_yaml_ievt_nosty_file        |  305.75 |  22.89x | 2189.10% |          0.19 |       0.04x |     -95.63% |
| ryml_yaml_ievt_nosty_str_file    |  448.35 |  33.57x | 3256.68% |          0.13 |       0.03x |     -97.02% |
| ryml_yaml_tree_nosty_str_reserve |  803.56 |  60.16x | 5916.10% |          0.07 |       0.02x |     -98.34% |
| ryml_yaml_tree_nosty_str         |  489.40 |  36.64x | 3564.05% |          0.12 |       0.03x |     -97.27% |
| ryml_yaml_tree_nosty_ostream     |  218.15 |  16.33x | 1533.24% |          0.27 |       0.06x |     -93.88% |
| ryml_yaml_tree_nosty_ofstream    |  208.60 |  15.62x | 1461.73% |          0.29 |       0.06x |     -93.60% |
| ryml_yaml_tree_nosty_file        |  270.00 |  20.21x | 1921.41% |          0.22 |       0.05x |     -95.05% |
| ryml_yaml_tree_nosty_str_file    |  474.63 |  35.53x | 3453.50% |          0.13 |       0.03x |     -97.19% |
| fyaml_str_reserve                |   58.78 |   4.40x |  340.07% |          1.01 |       0.23x |     -77.28% |
| fyaml_str                        |   59.36 |   4.44x |  344.41% |          1.00 |       0.23x |     -77.50% |
| fyaml_ostream                    |   51.34 |   3.84x |  284.38% |          1.16 |       0.26x |     -73.98% |
| yamlcpp_                         |   13.36 |   1.00x |    0.00% |          4.45 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```


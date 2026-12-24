## emit benchmark: tab-dense

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-tab-dense-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-tab-dense-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: tab-dense

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-tab-dense-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-tab-dense-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-tab-dense: MB/s](./ryml-bm-emit-tab-dense-all-mega_bytes_per_second.png)](./ryml-bm-emit-tab-dense-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-tab-dense: CPU time](./ryml-bm-emit-tab-dense-all-cpu_time_ms.png)](./ryml-bm-emit-tab-dense-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                          emit benchmark: tab-dense                                          |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  836.38 |  23.92x | 2292.32% |          0.87 |       0.04x |     -95.82% |
| ryml_yaml_ievt_str               |  891.64 |  25.50x | 2450.38% |          0.82 |       0.04x |     -96.08% |
| ryml_yaml_ievt_ostream           |  696.35 |  19.92x | 1891.78% |          1.04 |       0.05x |     -94.98% |
| ryml_yaml_ievt_ofstream          |  603.02 |  17.25x | 1624.83% |          1.21 |       0.06x |     -94.20% |
| ryml_yaml_ievt_file              |  683.93 |  19.56x | 1856.26% |          1.06 |       0.05x |     -94.89% |
| ryml_yaml_ievt_str_file          |  869.47 |  24.87x | 2386.95% |          0.84 |       0.04x |     -95.98% |
| ryml_yaml_tree_str_reserve       |  911.60 |  26.07x | 2507.46% |          0.80 |       0.04x |     -96.16% |
| ryml_yaml_tree_str               |  947.64 |  27.11x | 2610.53% |          0.77 |       0.04x |     -96.31% |
| ryml_yaml_tree_ostream           |  898.11 |  25.69x | 2468.87% |          0.81 |       0.04x |     -96.11% |
| ryml_yaml_tree_ofstream          |  759.94 |  21.74x | 2073.67% |          0.96 |       0.05x |     -95.40% |
| ryml_yaml_tree_file              |  717.08 |  20.51x | 1951.06% |          1.01 |       0.05x |     -95.12% |
| ryml_yaml_tree_str_file          |  902.31 |  25.81x | 2480.90% |          0.81 |       0.04x |     -96.13% |
| ryml_yaml_ievt_nosty_str_reserve |  856.09 |  24.49x | 2348.67% |          0.85 |       0.04x |     -95.92% |
| ryml_yaml_ievt_nosty_str         |  741.54 |  21.21x | 2021.05% |          0.98 |       0.05x |     -95.29% |
| ryml_yaml_ievt_nosty_ostream     |  678.91 |  19.42x | 1841.89% |          1.07 |       0.05x |     -94.85% |
| ryml_yaml_ievt_nosty_ofstream    |  619.73 |  17.73x | 1672.63% |          1.17 |       0.06x |     -94.36% |
| ryml_yaml_ievt_nosty_file        |  603.43 |  17.26x | 1625.99% |          1.20 |       0.06x |     -94.21% |
| ryml_yaml_ievt_nosty_str_file    |  720.74 |  20.62x | 1961.54% |          1.01 |       0.05x |     -95.15% |
| ryml_yaml_tree_nosty_str_reserve |  911.76 |  26.08x | 2507.91% |          0.80 |       0.04x |     -96.17% |
| ryml_yaml_tree_nosty_str         |  785.68 |  22.47x | 2147.28% |          0.93 |       0.04x |     -95.55% |
| ryml_yaml_tree_nosty_ostream     |  708.29 |  20.26x | 1925.93% |          1.03 |       0.05x |     -95.06% |
| ryml_yaml_tree_nosty_ofstream    |  652.96 |  18.68x | 1767.68% |          1.11 |       0.05x |     -94.65% |
| ryml_yaml_tree_nosty_file        |  664.90 |  19.02x | 1801.81% |          1.09 |       0.05x |     -94.74% |
| ryml_yaml_tree_nosty_str_file    |  753.53 |  21.55x | 2055.33% |          0.96 |       0.05x |     -95.36% |
| fyaml_str_reserve                |   40.43 |   1.16x |   15.64% |         17.98 |       0.86x |     -13.53% |
| fyaml_str                        |   40.55 |   1.16x |   15.99% |         17.93 |       0.86x |     -13.79% |
| fyaml_ostream                    |   38.69 |   1.11x |   10.65% |         18.79 |       0.90x |      -9.63% |
| yamlcpp_                         |   34.96 |   1.00x |    0.00% |         20.79 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```


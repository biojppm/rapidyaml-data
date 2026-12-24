## emit benchmark: colon-dense

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-colon-dense-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-colon-dense-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: colon-dense

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-colon-dense-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-colon-dense-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-colon-dense: MB/s](./ryml-bm-emit-colon-dense-all-mega_bytes_per_second.png)](./ryml-bm-emit-colon-dense-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-colon-dense: CPU time](./ryml-bm-emit-colon-dense-all-cpu_time_ms.png)](./ryml-bm-emit-colon-dense-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                         emit benchmark: colon-dense                                          |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1449.13 | 194.91x | 19391.50% |          2.14 |       0.01x |     -99.49% |
| ryml_yaml_ievt_str               | 1633.27 | 219.68x | 21868.31% |          1.90 |       0.00x |     -99.54% |
| ryml_yaml_ievt_ostream           | 1538.83 | 206.98x | 20597.94% |          2.02 |       0.00x |     -99.52% |
| ryml_yaml_ievt_ofstream          | 1390.17 | 186.98x | 18598.38% |          2.23 |       0.01x |     -99.47% |
| ryml_yaml_ievt_file              | 1271.24 | 170.99x | 16998.71% |          2.44 |       0.01x |     -99.42% |
| ryml_yaml_ievt_str_file          | 1492.02 | 200.68x | 19968.39% |          2.08 |       0.00x |     -99.50% |
| ryml_yaml_tree_str_reserve       | 1898.18 | 255.31x | 25431.41% |          1.64 |       0.00x |     -99.61% |
| ryml_yaml_tree_str               | 2042.55 | 274.73x | 27373.21% |          1.52 |       0.00x |     -99.64% |
| ryml_yaml_tree_ostream           | 1497.24 | 201.39x | 20038.60% |          2.07 |       0.00x |     -99.50% |
| ryml_yaml_tree_ofstream          | 1367.94 | 183.99x | 18299.48% |          2.27 |       0.01x |     -99.46% |
| ryml_yaml_tree_file              | 1458.92 | 196.23x | 19523.18% |          2.13 |       0.01x |     -99.49% |
| ryml_yaml_tree_str_file          | 1699.63 | 228.61x | 22760.85% |          1.83 |       0.00x |     -99.56% |
| ryml_yaml_ievt_nosty_str_reserve | 1386.67 | 186.51x | 18551.33% |          2.24 |       0.01x |     -99.46% |
| ryml_yaml_ievt_nosty_str         |  490.52 |  65.98x |  6497.75% |          6.33 |       0.02x |     -98.48% |
| ryml_yaml_ievt_nosty_ostream     |  479.74 |  64.53x |  6352.75% |          6.48 |       0.02x |     -98.45% |
| ryml_yaml_ievt_nosty_ofstream    |  490.00 |  65.91x |  6490.78% |          6.34 |       0.02x |     -98.48% |
| ryml_yaml_ievt_nosty_file        |  453.15 |  60.95x |  5995.13% |          6.86 |       0.02x |     -98.36% |
| ryml_yaml_ievt_nosty_str_file    |  499.17 |  67.14x |  6614.01% |          6.22 |       0.01x |     -98.51% |
| ryml_yaml_tree_nosty_str_reserve | 1850.87 | 248.95x | 24795.11% |          1.68 |       0.00x |     -99.60% |
| ryml_yaml_tree_nosty_str         |  527.28 |  70.92x |  6992.19% |          5.89 |       0.01x |     -98.59% |
| ryml_yaml_tree_nosty_ostream     |  479.79 |  64.53x |  6353.45% |          6.47 |       0.02x |     -98.45% |
| ryml_yaml_tree_nosty_ofstream    |  442.63 |  59.54x |  5853.62% |          7.02 |       0.02x |     -98.32% |
| ryml_yaml_tree_nosty_file        |  476.80 |  64.13x |  6313.12% |          6.52 |       0.02x |     -98.44% |
| ryml_yaml_tree_nosty_str_file    |  518.90 |  69.79x |  6879.43% |          5.99 |       0.01x |     -98.57% |
| fyaml_str_reserve                |   42.31 |   5.69x |   469.14% |         73.42 |       0.18x |     -82.43% |
| fyaml_str                        |   42.01 |   5.65x |   465.02% |         73.95 |       0.18x |     -82.30% |
| fyaml_ostream                    |   41.81 |   5.62x |   462.40% |         74.30 |       0.18x |     -82.22% |
| yamlcpp_                         |    7.43 |   1.00x |     0.00% |        417.86 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


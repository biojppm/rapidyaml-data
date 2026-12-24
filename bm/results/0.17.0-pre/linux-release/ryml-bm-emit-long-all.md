## emit benchmark: long

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-long-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-long-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: long

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-long-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-long-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-long: MB/s](./ryml-bm-emit-long-all-mega_bytes_per_second.png)](./ryml-bm-emit-long-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-long: CPU time](./ryml-bm-emit-long-all-cpu_time_ms.png)](./ryml-bm-emit-long-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                             emit benchmark: long                                             |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1769.10 | 213.80x | 21279.83% |          0.45 |       0.00x |     -99.53% |
| ryml_yaml_ievt_str               | 2011.68 | 243.11x | 24211.45% |          0.40 |       0.00x |     -99.59% |
| ryml_yaml_ievt_ostream           | 2353.83 | 284.46x | 28346.46% |          0.34 |       0.00x |     -99.65% |
| ryml_yaml_ievt_ofstream          | 2365.00 | 285.81x | 28481.43% |          0.34 |       0.00x |     -99.65% |
| ryml_yaml_ievt_file              | 1815.93 | 219.46x | 21845.80% |          0.44 |       0.00x |     -99.54% |
| ryml_yaml_ievt_str_file          | 1816.58 | 219.54x | 21853.73% |          0.44 |       0.00x |     -99.54% |
| ryml_yaml_tree_str_reserve       | 2449.69 | 296.05x | 29504.88% |          0.33 |       0.00x |     -99.66% |
| ryml_yaml_tree_str               | 2675.16 | 323.30x | 32229.74% |          0.30 |       0.00x |     -99.69% |
| ryml_yaml_tree_ostream           | 2357.39 | 284.90x | 28389.51% |          0.34 |       0.00x |     -99.65% |
| ryml_yaml_tree_ofstream          | 2363.63 | 285.65x | 28464.83% |          0.34 |       0.00x |     -99.65% |
| ryml_yaml_tree_file              | 2335.02 | 282.19x | 28119.14% |          0.34 |       0.00x |     -99.65% |
| ryml_yaml_tree_str_file          | 2332.38 | 281.87x | 28087.17% |          0.34 |       0.00x |     -99.65% |
| ryml_yaml_ievt_nosty_str_reserve | 1762.55 | 213.01x | 21200.68% |          0.45 |       0.00x |     -99.53% |
| ryml_yaml_ievt_nosty_str         | 1346.46 | 162.72x | 16172.26% |          0.59 |       0.01x |     -99.39% |
| ryml_yaml_ievt_nosty_ostream     | 1490.91 | 180.18x | 17917.94% |          0.54 |       0.01x |     -99.44% |
| ryml_yaml_ievt_nosty_ofstream    | 1488.76 | 179.92x | 17891.96% |          0.54 |       0.01x |     -99.44% |
| ryml_yaml_ievt_nosty_file        | 1253.75 | 151.52x | 15051.82% |          0.64 |       0.01x |     -99.34% |
| ryml_yaml_ievt_nosty_str_file    | 1256.06 | 151.80x | 15079.75% |          0.64 |       0.01x |     -99.34% |
| ryml_yaml_tree_nosty_str_reserve | 2447.34 | 295.77x | 29476.56% |          0.33 |       0.00x |     -99.66% |
| ryml_yaml_tree_nosty_str         | 1606.47 | 194.14x | 19314.48% |          0.50 |       0.01x |     -99.48% |
| ryml_yaml_tree_nosty_ostream     | 1497.04 | 180.92x | 17992.02% |          0.53 |       0.01x |     -99.45% |
| ryml_yaml_tree_nosty_ofstream    | 1490.00 | 180.07x | 17906.94% |          0.54 |       0.01x |     -99.44% |
| ryml_yaml_tree_nosty_file        | 1478.72 | 178.71x | 17770.54% |          0.54 |       0.01x |     -99.44% |
| ryml_yaml_tree_nosty_str_file    | 1480.79 | 178.96x | 17795.66% |          0.54 |       0.01x |     -99.44% |
| fyaml_str_reserve                |   52.03 |   6.29x |   528.78% |         15.38 |       0.16x |     -84.10% |
| fyaml_str                        |   52.23 |   6.31x |   531.16% |         15.32 |       0.16x |     -84.16% |
| fyaml_ostream                    |   52.51 |   6.35x |   534.65% |         15.24 |       0.16x |     -84.24% |
| yamlcpp_                         |    8.27 |   1.00x |     0.00% |         96.71 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


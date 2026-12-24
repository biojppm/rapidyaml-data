## emit benchmark: url32

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-url32-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-url32-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: url32

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-url32-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-url32-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-url32: MB/s](./ryml-bm-emit-url32-all-mega_bytes_per_second.png)](./ryml-bm-emit-url32-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-url32: CPU time](./ryml-bm-emit-url32-all-cpu_time_ms.png)](./ryml-bm-emit-url32-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                            emit benchmark: url32                                             |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  788.80 | 106.13x | 10512.76% |          0.56 |       0.01x |     -99.06% |
| ryml_yaml_ievt_str               |  818.27 | 110.09x | 10909.13% |          0.54 |       0.01x |     -99.09% |
| ryml_yaml_ievt_ostream           |  628.47 |  84.56x |  8355.64% |          0.70 |       0.01x |     -98.82% |
| ryml_yaml_ievt_ofstream          |  551.35 |  74.18x |  7317.99% |          0.80 |       0.01x |     -98.65% |
| ryml_yaml_ievt_file              |  561.54 |  75.55x |  7455.13% |          0.78 |       0.01x |     -98.68% |
| ryml_yaml_ievt_str_file          |  818.61 | 110.14x | 10913.72% |          0.54 |       0.01x |     -99.09% |
| ryml_yaml_tree_str_reserve       |  990.95 | 133.32x | 13232.48% |          0.44 |       0.01x |     -99.25% |
| ryml_yaml_tree_str               | 1024.36 | 137.82x | 13681.96% |          0.43 |       0.01x |     -99.27% |
| ryml_yaml_tree_ostream           |  686.05 |  92.30x |  9130.29% |          0.64 |       0.01x |     -98.92% |
| ryml_yaml_tree_ofstream          |  611.48 |  82.27x |  8126.97% |          0.72 |       0.01x |     -98.78% |
| ryml_yaml_tree_file              |  664.65 |  89.42x |  8842.30% |          0.66 |       0.01x |     -98.88% |
| ryml_yaml_tree_str_file          |  925.86 | 124.57x | 12356.70% |          0.47 |       0.01x |     -99.20% |
| ryml_yaml_ievt_nosty_str_reserve |  763.93 | 102.78x | 10178.07% |          0.57 |       0.01x |     -99.03% |
| ryml_yaml_ievt_nosty_str         |  408.30 |  54.93x |  5393.38% |          1.08 |       0.02x |     -98.18% |
| ryml_yaml_ievt_nosty_ostream     |  329.89 |  44.38x |  4338.42% |          1.33 |       0.02x |     -97.75% |
| ryml_yaml_ievt_nosty_ofstream    |  326.45 |  43.92x |  4292.14% |          1.34 |       0.02x |     -97.72% |
| ryml_yaml_ievt_nosty_file        |  320.92 |  43.18x |  4217.74% |          1.37 |       0.02x |     -97.68% |
| ryml_yaml_ievt_nosty_str_file    |  401.82 |  54.06x |  5306.15% |          1.09 |       0.02x |     -98.15% |
| ryml_yaml_tree_nosty_str_reserve |  987.48 | 132.86x | 13185.77% |          0.44 |       0.01x |     -99.25% |
| ryml_yaml_tree_nosty_str         |  463.41 |  62.35x |  6134.82% |          0.95 |       0.02x |     -98.40% |
| ryml_yaml_tree_nosty_ostream     |  373.93 |  50.31x |  4930.88% |          1.17 |       0.02x |     -98.01% |
| ryml_yaml_tree_nosty_ofstream    |  350.99 |  47.22x |  4622.36% |          1.25 |       0.02x |     -97.88% |
| ryml_yaml_tree_nosty_file        |  362.70 |  48.80x |  4779.79% |          1.21 |       0.02x |     -97.95% |
| ryml_yaml_tree_nosty_str_file    |  449.86 |  60.52x |  5952.48% |          0.98 |       0.02x |     -98.35% |
| fyaml_str_reserve                |   46.11 |   6.20x |   520.42% |          9.52 |       0.16x |     -83.88% |
| fyaml_str                        |   46.10 |   6.20x |   520.21% |          9.52 |       0.16x |     -83.88% |
| fyaml_ostream                    |   44.69 |   6.01x |   501.33% |          9.82 |       0.17x |     -83.37% |
| yamlcpp_                         |    7.43 |   1.00x |     0.00% |         59.07 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


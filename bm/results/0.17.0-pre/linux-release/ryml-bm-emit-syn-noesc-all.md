## emit benchmark: syn-noesc

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-syn-noesc-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-syn-noesc-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: syn-noesc

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-syn-noesc-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-syn-noesc-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-syn-noesc: MB/s](./ryml-bm-emit-syn-noesc-all-mega_bytes_per_second.png)](./ryml-bm-emit-syn-noesc-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-syn-noesc: CPU time](./ryml-bm-emit-syn-noesc-all-cpu_time_ms.png)](./ryml-bm-emit-syn-noesc-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                          emit benchmark: syn-noesc                                           |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  676.90 |  84.93x |  8392.92% |          1.40 |       0.01x |     -98.82% |
| ryml_yaml_ievt_str               |  711.50 |  89.27x |  8827.07% |          1.34 |       0.01x |     -98.88% |
| ryml_yaml_ievt_ostream           |  583.64 |  73.23x |  7222.79% |          1.63 |       0.01x |     -98.63% |
| ryml_yaml_ievt_ofstream          |  443.35 |  55.63x |  5462.62% |          2.14 |       0.02x |     -98.20% |
| ryml_yaml_ievt_file              |  570.60 |  71.59x |  7059.17% |          1.67 |       0.01x |     -98.60% |
| ryml_yaml_ievt_str_file          |  677.65 |  85.02x |  8402.33% |          1.40 |       0.01x |     -98.82% |
| ryml_yaml_tree_str_reserve       |  616.97 |  77.41x |  7641.04% |          1.54 |       0.01x |     -98.71% |
| ryml_yaml_tree_str               |  631.05 |  79.18x |  7817.67% |          1.51 |       0.01x |     -98.74% |
| ryml_yaml_tree_ostream           |  787.86 |  98.85x |  9785.16% |          1.21 |       0.01x |     -98.99% |
| ryml_yaml_tree_ofstream          |  734.30 |  92.13x |  9113.14% |          1.29 |       0.01x |     -98.91% |
| ryml_yaml_tree_file              |  593.38 |  74.45x |  7344.99% |          1.60 |       0.01x |     -98.66% |
| ryml_yaml_tree_str_file          |  601.75 |  75.50x |  7450.10% |          1.58 |       0.01x |     -98.68% |
| ryml_yaml_ievt_nosty_str_reserve |  679.90 |  85.31x |  8430.63% |          1.40 |       0.01x |     -98.83% |
| ryml_yaml_ievt_nosty_str         |  759.61 |  95.31x |  9430.64% |          1.25 |       0.01x |     -98.95% |
| ryml_yaml_ievt_nosty_ostream     |  647.35 |  81.22x |  8022.21% |          1.47 |       0.01x |     -98.77% |
| ryml_yaml_ievt_nosty_ofstream    |  626.36 |  78.59x |  7758.82% |          1.52 |       0.01x |     -98.73% |
| ryml_yaml_ievt_nosty_file        |  596.73 |  74.87x |  7387.09% |          1.59 |       0.01x |     -98.66% |
| ryml_yaml_ievt_nosty_str_file    |  719.04 |  90.22x |  8921.60% |          1.32 |       0.01x |     -98.89% |
| ryml_yaml_tree_nosty_str_reserve |  616.42 |  77.34x |  7634.05% |          1.54 |       0.01x |     -98.71% |
| ryml_yaml_tree_nosty_str         |  842.99 | 105.77x | 10476.87% |          1.13 |       0.01x |     -99.05% |
| ryml_yaml_tree_nosty_ostream     |  675.94 |  84.81x |  8380.91% |          1.41 |       0.01x |     -98.82% |
| ryml_yaml_tree_nosty_ofstream    |  643.58 |  80.75x |  7974.90% |          1.48 |       0.01x |     -98.76% |
| ryml_yaml_tree_nosty_file        |  657.56 |  82.50x |  8150.34% |          1.44 |       0.01x |     -98.79% |
| ryml_yaml_tree_nosty_str_file    |  791.68 |  99.33x |  9833.02% |          1.20 |       0.01x |     -98.99% |
| fyaml_str_reserve                |  343.93 |  43.15x |  4215.28% |          2.76 |       0.02x |     -97.68% |
| fyaml_str                        |  343.96 |  43.16x |  4215.56% |          2.76 |       0.02x |     -97.68% |
| fyaml_ostream                    |  301.34 |  37.81x |  3680.87% |          3.15 |       0.03x |     -97.36% |
| yamlcpp_                         |    7.97 |   1.00x |     0.00% |        119.21 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


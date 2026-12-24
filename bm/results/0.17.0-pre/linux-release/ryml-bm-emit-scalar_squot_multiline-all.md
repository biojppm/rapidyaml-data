## emit benchmark: scalar_squot_multiline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-scalar_squot_multiline-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-scalar_squot_multiline-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: scalar_squot_multiline

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-scalar_squot_multiline-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-scalar_squot_multiline-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_squot_multiline: MB/s](./ryml-bm-emit-scalar_squot_multiline-all-mega_bytes_per_second.png)](./ryml-bm-emit-scalar_squot_multiline-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_squot_multiline: CPU time](./ryml-bm-emit-scalar_squot_multiline-all-cpu_time_ms.png)](./ryml-bm-emit-scalar_squot_multiline-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                    emit benchmark: scalar_squot_multiline                                    |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1822.50 | 203.10x | 20210.06% |          0.04 |       0.00x |     -99.51% |
| ryml_yaml_ievt_str               | 2002.75 | 223.19x | 22218.79% |          0.04 |       0.00x |     -99.55% |
| ryml_yaml_ievt_ostream           | 1246.09 | 138.87x | 13786.51% |          0.06 |       0.01x |     -99.28% |
| ryml_yaml_ievt_ofstream          | 1121.02 | 124.93x | 12392.77% |          0.06 |       0.01x |     -99.20% |
| ryml_yaml_ievt_file              | 1138.87 | 126.92x | 12591.65% |          0.06 |       0.01x |     -99.21% |
| ryml_yaml_ievt_str_file          | 1824.76 | 203.35x | 20235.34% |          0.04 |       0.00x |     -99.51% |
| ryml_yaml_tree_str_reserve       | 1359.49 | 151.50x | 15050.30% |          0.05 |       0.01x |     -99.34% |
| ryml_yaml_tree_str               | 1419.32 | 158.17x | 15717.03% |          0.05 |       0.01x |     -99.37% |
| ryml_yaml_tree_ostream           | 1696.29 | 189.04x | 18803.55% |          0.04 |       0.01x |     -99.47% |
| ryml_yaml_tree_ofstream          | 1465.69 | 163.34x | 16233.74% |          0.05 |       0.01x |     -99.39% |
| ryml_yaml_tree_file              | 1499.02 | 167.05x | 16605.20% |          0.05 |       0.01x |     -99.40% |
| ryml_yaml_tree_str_file          | 1330.72 | 148.30x | 14729.67% |          0.05 |       0.01x |     -99.33% |
| ryml_yaml_ievt_nosty_str_reserve | 1820.95 | 202.93x | 20192.82% |          0.04 |       0.00x |     -99.51% |
| ryml_yaml_ievt_nosty_str         |  891.86 |  99.39x |  9838.96% |          0.08 |       0.01x |     -98.99% |
| ryml_yaml_ievt_nosty_ostream     |  938.89 | 104.63x | 10363.07% |          0.08 |       0.01x |     -99.04% |
| ryml_yaml_ievt_nosty_ofstream    |  877.63 |  97.80x |  9680.38% |          0.08 |       0.01x |     -98.98% |
| ryml_yaml_ievt_nosty_file        |  794.01 |  88.49x |  8748.53% |          0.09 |       0.01x |     -98.87% |
| ryml_yaml_ievt_nosty_str_file    |  854.05 |  95.18x |  9417.63% |          0.08 |       0.01x |     -98.95% |
| ryml_yaml_tree_nosty_str_reserve | 1361.42 | 151.72x | 15071.73% |          0.05 |       0.01x |     -99.34% |
| ryml_yaml_tree_nosty_str         |  992.96 | 110.66x | 10965.61% |          0.07 |       0.01x |     -99.10% |
| ryml_yaml_tree_nosty_ostream     |  940.56 | 104.82x | 10381.69% |          0.08 |       0.01x |     -99.05% |
| ryml_yaml_tree_nosty_ofstream    |  881.43 |  98.23x |  9722.70% |          0.08 |       0.01x |     -98.98% |
| ryml_yaml_tree_nosty_file        |  874.44 |  97.45x |  9644.87% |          0.08 |       0.01x |     -98.97% |
| ryml_yaml_tree_nosty_str_file    |  949.55 | 105.82x | 10481.92% |          0.08 |       0.01x |     -99.05% |
| fyaml_str_reserve                |   50.65 |   5.64x |   464.47% |          1.43 |       0.18x |     -82.28% |
| fyaml_str                        |   50.89 |   5.67x |   467.17% |          1.42 |       0.18x |     -82.37% |
| fyaml_ostream                    |   50.64 |   5.64x |   464.39% |          1.43 |       0.18x |     -82.28% |
| yamlcpp_                         |    8.97 |   1.00x |     0.00% |          8.05 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


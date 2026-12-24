## emit benchmark: invNames

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-invNames-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-invNames-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: invNames

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-invNames-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-invNames-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-invNames: MB/s](./ryml-bm-emit-invNames-all-mega_bytes_per_second.png)](./ryml-bm-emit-invNames-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-invNames: CPU time](./ryml-bm-emit-invNames-all-cpu_time_ms.png)](./ryml-bm-emit-invNames-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                           emit benchmark: invNames                                          |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  635.15 |  89.80x | 8879.76% |         43.62 |       0.01x |     -98.89% |
| ryml_yaml_ievt_str               |  662.00 |  93.59x | 9259.38% |         41.85 |       0.01x |     -98.93% |
| ryml_yaml_ievt_ostream           |  397.88 |  56.25x | 5525.24% |         69.64 |       0.02x |     -98.22% |
| ryml_yaml_ievt_ofstream          |  348.96 |  49.34x | 4833.64% |         79.40 |       0.02x |     -97.97% |
| ryml_yaml_ievt_file              |  387.38 |  54.77x | 5376.88% |         71.52 |       0.02x |     -98.17% |
| ryml_yaml_ievt_str_file          |  614.05 |  86.81x | 8581.49% |         45.12 |       0.01x |     -98.85% |
| ryml_yaml_tree_str_reserve       |  656.06 |  92.75x | 9175.41% |         42.23 |       0.01x |     -98.92% |
| ryml_yaml_tree_str               |  636.28 |  89.96x | 8895.85% |         43.55 |       0.01x |     -98.89% |
| ryml_yaml_tree_ostream           |  401.26 |  56.73x | 5573.10% |         69.05 |       0.02x |     -98.24% |
| ryml_yaml_tree_ofstream          |  361.92 |  51.17x | 5016.85% |         76.56 |       0.02x |     -98.05% |
| ryml_yaml_tree_file              |  405.83 |  57.38x | 5637.67% |         68.27 |       0.02x |     -98.26% |
| ryml_yaml_tree_str_file          |  575.56 |  81.37x | 8037.35% |         48.14 |       0.01x |     -98.77% |
| ryml_yaml_ievt_nosty_str_reserve |  636.64 |  90.01x | 8900.90% |         43.52 |       0.01x |     -98.89% |
| ryml_yaml_ievt_nosty_str         |  394.71 |  55.80x | 5480.50% |         70.20 |       0.02x |     -98.21% |
| ryml_yaml_ievt_nosty_ostream     |  282.46 |  39.93x | 3893.43% |         98.09 |       0.03x |     -97.50% |
| ryml_yaml_ievt_nosty_ofstream    |  257.92 |  36.46x | 3546.46% |        107.43 |       0.03x |     -97.26% |
| ryml_yaml_ievt_nosty_file        |  274.30 |  38.78x | 3778.14% |        101.01 |       0.03x |     -97.42% |
| ryml_yaml_ievt_nosty_str_file    |  375.15 |  53.04x | 5203.88% |         73.86 |       0.02x |     -98.11% |
| ryml_yaml_tree_nosty_str_reserve |  635.69 |  89.87x | 8887.41% |         43.59 |       0.01x |     -98.89% |
| ryml_yaml_tree_nosty_str         |  373.96 |  52.87x | 5187.13% |         74.09 |       0.02x |     -98.11% |
| ryml_yaml_tree_nosty_ostream     |  286.45 |  40.50x | 3949.86% |         96.73 |       0.02x |     -97.53% |
| ryml_yaml_tree_nosty_ofstream    |  266.75 |  37.71x | 3671.39% |        103.87 |       0.03x |     -97.35% |
| ryml_yaml_tree_nosty_file        |  287.47 |  40.64x | 3964.22% |         96.39 |       0.02x |     -97.54% |
| ryml_yaml_tree_nosty_str_file    |  346.62 |  49.00x | 4800.49% |         79.94 |       0.02x |     -97.96% |
| fyaml_str_reserve                |   19.79 |   2.80x |  179.85% |       1399.77 |       0.36x |     -64.27% |
| fyaml_str                        |   19.77 |   2.80x |  179.56% |       1401.23 |       0.36x |     -64.23% |
| fyaml_ostream                    |   19.36 |   2.74x |  173.74% |       1431.04 |       0.37x |     -63.47% |
| yamlcpp_                         |    7.07 |   1.00x |    0.00% |       3917.31 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```


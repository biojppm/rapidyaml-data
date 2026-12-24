## emit benchmark: cjk-dquo

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-cjk-dquo-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-cjk-dquo-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: cjk-dquo

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-cjk-dquo-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-cjk-dquo-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-cjk-dquo: MB/s](./ryml-bm-emit-cjk-dquo-all-mega_bytes_per_second.png)](./ryml-bm-emit-cjk-dquo-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-cjk-dquo: CPU time](./ryml-bm-emit-cjk-dquo-all-cpu_time_ms.png)](./ryml-bm-emit-cjk-dquo-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                           emit benchmark: cjk-dquo                                           |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  675.88 |  86.28x |  8528.33% |          0.48 |       0.01x |     -98.84% |
| ryml_yaml_ievt_str               |  716.10 |  91.42x |  9041.79% |          0.46 |       0.01x |     -98.91% |
| ryml_yaml_ievt_ostream           |  590.03 |  75.32x |  7432.39% |          0.55 |       0.01x |     -98.67% |
| ryml_yaml_ievt_ofstream          |  689.86 |  88.07x |  8706.89% |          0.47 |       0.01x |     -98.86% |
| ryml_yaml_ievt_file              |  532.29 |  67.95x |  6695.24% |          0.61 |       0.01x |     -98.53% |
| ryml_yaml_ievt_str_file          |  685.65 |  87.53x |  8653.14% |          0.48 |       0.01x |     -98.86% |
| ryml_yaml_tree_str_reserve       | 1011.68 | 129.15x | 12815.16% |          0.32 |       0.01x |     -99.23% |
| ryml_yaml_tree_str               | 1030.05 | 131.50x | 13049.77% |          0.32 |       0.01x |     -99.24% |
| ryml_yaml_tree_ostream           |  590.97 |  75.44x |  7444.38% |          0.55 |       0.01x |     -98.67% |
| ryml_yaml_tree_ofstream          |  556.64 |  71.06x |  7006.13% |          0.59 |       0.01x |     -98.59% |
| ryml_yaml_tree_file              |  592.24 |  75.61x |  7460.58% |          0.55 |       0.01x |     -98.68% |
| ryml_yaml_tree_str_file          |  994.16 | 126.92x | 12591.55% |          0.33 |       0.01x |     -99.21% |
| ryml_yaml_ievt_nosty_str_reserve |  683.42 |  87.25x |  8624.59% |          0.48 |       0.01x |     -98.85% |
| ryml_yaml_ievt_nosty_str         |  769.83 |  98.28x |  9727.73% |          0.43 |       0.01x |     -98.98% |
| ryml_yaml_ievt_nosty_ostream     |  695.63 |  88.81x |  8780.50% |          0.47 |       0.01x |     -98.87% |
| ryml_yaml_ievt_nosty_ofstream    |  641.67 |  81.92x |  8091.69% |          0.51 |       0.01x |     -98.78% |
| ryml_yaml_ievt_nosty_file        |  614.24 |  78.41x |  7741.43% |          0.53 |       0.01x |     -98.72% |
| ryml_yaml_ievt_nosty_str_file    |  749.23 |  95.65x |  9464.77% |          0.44 |       0.01x |     -98.95% |
| ryml_yaml_tree_nosty_str_reserve |  999.31 | 127.57x | 12657.30% |          0.33 |       0.01x |     -99.22% |
| ryml_yaml_tree_nosty_str         |  863.01 | 110.17x | 10917.32% |          0.38 |       0.01x |     -99.09% |
| ryml_yaml_tree_nosty_ostream     |  718.53 |  91.73x |  9072.83% |          0.46 |       0.01x |     -98.91% |
| ryml_yaml_tree_nosty_ofstream    |  660.85 |  84.37x |  8336.53% |          0.50 |       0.01x |     -98.81% |
| ryml_yaml_tree_nosty_file        |  667.81 |  85.25x |  8425.28% |          0.49 |       0.01x |     -98.83% |
| ryml_yaml_tree_nosty_str_file    |  820.50 | 104.75x | 10374.58% |          0.40 |       0.01x |     -99.05% |
| fyaml_str_reserve                |  265.37 |  33.88x |  3287.75% |          1.23 |       0.03x |     -97.05% |
| fyaml_str                        |  268.02 |  34.22x |  3321.62% |          1.22 |       0.03x |     -97.08% |
| fyaml_ostream                    |  229.04 |  29.24x |  2823.96% |          1.43 |       0.03x |     -96.58% |
| yamlcpp_                         |    7.83 |   1.00x |     0.00% |         41.78 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


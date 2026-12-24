## emit benchmark: dquo-regex

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dquo-regex-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dquo-regex-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dquo-regex

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dquo-regex-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dquo-regex-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dquo-regex: MB/s](./ryml-bm-emit-dquo-regex-all-mega_bytes_per_second.png)](./ryml-bm-emit-dquo-regex-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dquo-regex: CPU time](./ryml-bm-emit-dquo-regex-all-cpu_time_ms.png)](./ryml-bm-emit-dquo-regex-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                          emit benchmark: dquo-regex                                         |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  517.80 |  50.21x | 4920.95% |          0.54 |       0.02x |     -98.01% |
| ryml_yaml_ievt_str               |  535.40 |  51.92x | 5091.60% |          0.53 |       0.02x |     -98.07% |
| ryml_yaml_ievt_ostream           |  252.15 |  24.45x | 2345.02% |          1.12 |       0.04x |     -95.91% |
| ryml_yaml_ievt_ofstream          |  214.28 |  20.78x | 1977.81% |          1.32 |       0.05x |     -95.19% |
| ryml_yaml_ievt_file              |  270.86 |  26.26x | 2526.41% |          1.04 |       0.04x |     -96.19% |
| ryml_yaml_ievt_str_file          |  512.80 |  49.72x | 4872.47% |          0.55 |       0.02x |     -97.99% |
| ryml_yaml_tree_str_reserve       |  509.04 |  49.36x | 4836.02% |          0.55 |       0.02x |     -97.97% |
| ryml_yaml_tree_str               |  515.40 |  49.98x | 4897.68% |          0.55 |       0.02x |     -98.00% |
| ryml_yaml_tree_ostream           |  296.48 |  28.75x | 2774.90% |          0.95 |       0.03x |     -96.52% |
| ryml_yaml_tree_ofstream          |  257.66 |  24.98x | 2398.46% |          1.09 |       0.04x |     -96.00% |
| ryml_yaml_tree_file              |  284.18 |  27.56x | 2655.59% |          0.99 |       0.04x |     -96.37% |
| ryml_yaml_tree_str_file          |  518.57 |  50.28x | 4928.45% |          0.54 |       0.02x |     -98.01% |
| ryml_yaml_ievt_nosty_str_reserve |  518.95 |  50.32x | 4932.10% |          0.54 |       0.02x |     -98.01% |
| ryml_yaml_ievt_nosty_str         |  488.87 |  47.40x | 4640.44% |          0.58 |       0.02x |     -97.89% |
| ryml_yaml_ievt_nosty_ostream     |  405.84 |  39.35x | 3835.35% |          0.69 |       0.03x |     -97.46% |
| ryml_yaml_ievt_nosty_ofstream    |  376.96 |  36.55x | 3555.33% |          0.75 |       0.03x |     -97.26% |
| ryml_yaml_ievt_nosty_file        |  375.49 |  36.41x | 3541.02% |          0.75 |       0.03x |     -97.25% |
| ryml_yaml_ievt_nosty_str_file    |  480.23 |  46.57x | 4556.66% |          0.59 |       0.02x |     -97.85% |
| ryml_yaml_tree_nosty_str_reserve |  523.70 |  50.78x | 4978.18% |          0.54 |       0.02x |     -98.03% |
| ryml_yaml_tree_nosty_str         |  531.30 |  51.52x | 5051.90% |          0.53 |       0.02x |     -98.06% |
| ryml_yaml_tree_nosty_ostream     |  446.40 |  43.29x | 4228.64% |          0.63 |       0.02x |     -97.69% |
| ryml_yaml_tree_nosty_ofstream    |  408.01 |  39.56x | 3856.40% |          0.69 |       0.03x |     -97.47% |
| ryml_yaml_tree_nosty_file        |  420.19 |  40.74x | 3974.50% |          0.67 |       0.02x |     -97.55% |
| ryml_yaml_tree_nosty_str_file    |  517.89 |  50.22x | 4921.87% |          0.54 |       0.02x |     -98.01% |
| fyaml_str_reserve                |   39.65 |   3.84x |  284.50% |          7.11 |       0.26x |     -73.99% |
| fyaml_str                        |   39.62 |   3.84x |  284.16% |          7.12 |       0.26x |     -73.97% |
| fyaml_ostream                    |   38.43 |   3.73x |  272.67% |          7.33 |       0.27x |     -73.17% |
| yamlcpp_                         |   10.31 |   1.00x |    0.00% |         27.33 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```


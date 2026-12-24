## emit benchmark: combase

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-combase-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-combase-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: combase

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-combase-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-combase-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-combase: MB/s](./ryml-bm-emit-combase-all-mega_bytes_per_second.png)](./ryml-bm-emit-combase-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-combase: CPU time](./ryml-bm-emit-combase-all-cpu_time_ms.png)](./ryml-bm-emit-combase-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                           emit benchmark: combase                                            |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  987.82 |  99.95x |  9894.56% |        148.52 |       0.01x |     -99.00% |
| ryml_yaml_ievt_str               | 1008.19 | 102.01x | 10100.70% |        145.52 |       0.01x |     -99.02% |
| ryml_yaml_ievt_ostream           |  383.83 |  38.84x |  3783.57% |        382.23 |       0.03x |     -97.43% |
| ryml_yaml_ievt_ofstream          |  373.00 |  37.74x |  3673.92% |        393.34 |       0.03x |     -97.35% |
| ryml_yaml_ievt_file              |  459.12 |  46.45x |  4545.26% |        319.56 |       0.02x |     -97.85% |
| ryml_yaml_ievt_str_file          |  908.34 |  91.90x |  9090.47% |        161.52 |       0.01x |     -98.91% |
| ryml_yaml_tree_str_reserve       |  929.94 |  94.09x |  9308.97% |        157.77 |       0.01x |     -98.94% |
| ryml_yaml_tree_str               |  750.15 |  75.90x |  7489.92% |        195.58 |       0.01x |     -98.68% |
| ryml_yaml_tree_ostream           |  395.34 |  40.00x |  3899.95% |        371.11 |       0.03x |     -97.50% |
| ryml_yaml_tree_ofstream          |  389.35 |  39.39x |  3839.37% |        376.82 |       0.03x |     -97.46% |
| ryml_yaml_tree_file              |  506.46 |  51.24x |  5024.23% |        289.69 |       0.02x |     -98.05% |
| ryml_yaml_tree_str_file          |  664.98 |  67.28x |  6628.17% |        220.63 |       0.01x |     -98.51% |
| ryml_yaml_ievt_nosty_str_reserve |  983.75 |  99.53x |  9853.42% |        149.14 |       0.01x |     -99.00% |
| ryml_yaml_ievt_nosty_str         |  573.38 |  58.01x |  5701.36% |        255.88 |       0.02x |     -98.28% |
| ryml_yaml_ievt_nosty_ostream     |  306.66 |  31.03x |  3002.70% |        478.43 |       0.03x |     -96.78% |
| ryml_yaml_ievt_nosty_ofstream    |  300.21 |  30.37x |  2937.50% |        488.70 |       0.03x |     -96.71% |
| ryml_yaml_ievt_nosty_file        |  350.49 |  35.46x |  3446.15% |        418.60 |       0.03x |     -97.18% |
| ryml_yaml_ievt_nosty_str_file    |  528.37 |  53.46x |  5245.95% |        277.67 |       0.02x |     -98.13% |
| ryml_yaml_tree_nosty_str_reserve |  940.29 |  95.14x |  9413.74% |        156.03 |       0.01x |     -98.95% |
| ryml_yaml_tree_nosty_str         |  428.54 |  43.36x |  4235.91% |        342.36 |       0.02x |     -97.69% |
| ryml_yaml_tree_nosty_ostream     |  286.15 |  28.95x |  2795.23% |        512.72 |       0.03x |     -96.55% |
| ryml_yaml_tree_nosty_ofstream    |  288.28 |  29.17x |  2816.73% |        508.94 |       0.03x |     -96.57% |
| ryml_yaml_tree_nosty_file        |  371.23 |  37.56x |  3656.01% |        395.21 |       0.03x |     -97.34% |
| ryml_yaml_tree_nosty_str_file    |  400.31 |  40.50x |  3950.23% |        366.51 |       0.02x |     -97.53% |
| fyaml_str_reserve                |   33.99 |   3.44x |   243.92% |       4316.23 |       0.29x |     -70.92% |
| fyaml_str                        |   34.88 |   3.53x |   252.92% |       4206.12 |       0.28x |     -71.67% |
| fyaml_ostream                    |   33.18 |   3.36x |   235.72% |       4421.58 |       0.30x |     -70.21% |
| yamlcpp_                         |    9.88 |   1.00x |     0.00% |      14844.29 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


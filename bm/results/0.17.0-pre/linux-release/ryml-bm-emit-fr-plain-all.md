## emit benchmark: fr-plain

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-fr-plain-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-fr-plain-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: fr-plain

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-fr-plain-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-fr-plain-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-fr-plain: MB/s](./ryml-bm-emit-fr-plain-all-mega_bytes_per_second.png)](./ryml-bm-emit-fr-plain-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-fr-plain: CPU time](./ryml-bm-emit-fr-plain-all-cpu_time_ms.png)](./ryml-bm-emit-fr-plain-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                           emit benchmark: fr-plain                                           |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  955.04 | 122.24x | 12123.72% |          0.18 |       0.01x |     -99.18% |
| ryml_yaml_ievt_str               |  998.79 | 127.84x | 12683.68% |          0.17 |       0.01x |     -99.22% |
| ryml_yaml_ievt_ostream           |  770.22 |  98.58x |  9758.23% |          0.22 |       0.01x |     -98.99% |
| ryml_yaml_ievt_ofstream          |  676.31 |  86.56x |  8556.19% |          0.25 |       0.01x |     -98.84% |
| ryml_yaml_ievt_file              |  690.48 |  88.38x |  8737.57% |          0.25 |       0.01x |     -98.87% |
| ryml_yaml_ievt_str_file          |  952.95 | 121.97x | 12097.09% |          0.18 |       0.01x |     -99.18% |
| ryml_yaml_tree_str_reserve       | 1148.97 | 147.06x | 14605.93% |          0.15 |       0.01x |     -99.32% |
| ryml_yaml_tree_str               | 1187.66 | 152.01x | 15101.07% |          0.14 |       0.01x |     -99.34% |
| ryml_yaml_tree_ostream           |  822.71 | 105.30x | 10430.02% |          0.21 |       0.01x |     -99.05% |
| ryml_yaml_tree_ofstream          |  720.07 |  92.16x |  9116.35% |          0.24 |       0.01x |     -98.91% |
| ryml_yaml_tree_file              |  786.72 | 100.69x |  9969.40% |          0.22 |       0.01x |     -99.01% |
| ryml_yaml_tree_str_file          | 1127.72 | 144.34x | 14333.95% |          0.15 |       0.01x |     -99.31% |
| ryml_yaml_ievt_nosty_str_reserve |  941.18 | 120.46x | 11946.37% |          0.18 |       0.01x |     -99.17% |
| ryml_yaml_ievt_nosty_str         |  518.18 |  66.32x |  6532.26% |          0.33 |       0.02x |     -98.49% |
| ryml_yaml_ievt_nosty_ostream     |  438.14 |  56.08x |  5507.80% |          0.39 |       0.02x |     -98.22% |
| ryml_yaml_ievt_nosty_ofstream    |  417.39 |  53.42x |  5242.21% |          0.41 |       0.02x |     -98.13% |
| ryml_yaml_ievt_nosty_file        |  408.15 |  52.24x |  5124.01% |          0.42 |       0.02x |     -98.09% |
| ryml_yaml_ievt_nosty_str_file    |  506.34 |  64.81x |  6380.70% |          0.34 |       0.02x |     -98.46% |
| ryml_yaml_tree_nosty_str_reserve | 1154.65 | 147.79x | 14678.64% |          0.15 |       0.01x |     -99.32% |
| ryml_yaml_tree_nosty_str         |  567.37 |  72.62x |  7161.92% |          0.30 |       0.01x |     -98.62% |
| ryml_yaml_tree_nosty_ostream     |  473.91 |  60.66x |  5965.68% |          0.36 |       0.02x |     -98.35% |
| ryml_yaml_tree_nosty_ofstream    |  443.75 |  56.80x |  5579.67% |          0.38 |       0.02x |     -98.24% |
| ryml_yaml_tree_nosty_file        |  448.48 |  57.40x |  5640.20% |          0.38 |       0.02x |     -98.26% |
| ryml_yaml_tree_nosty_str_file    |  555.39 |  71.09x |  7008.55% |          0.31 |       0.01x |     -98.59% |
| fyaml_str_reserve                |   40.17 |   5.14x |   414.11% |          4.25 |       0.19x |     -80.55% |
| fyaml_str                        |   39.94 |   5.11x |   411.24% |          4.27 |       0.20x |     -80.44% |
| fyaml_ostream                    |   39.47 |   5.05x |   405.22% |          4.33 |       0.20x |     -80.21% |
| yamlcpp_                         |    7.81 |   1.00x |     0.00% |         21.85 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


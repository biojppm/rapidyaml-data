## emit benchmark: mid-config

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-mid-config-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-mid-config-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: mid-config

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-mid-config-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-mid-config-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-mid-config: MB/s](./ryml-bm-emit-mid-config-all-mega_bytes_per_second.png)](./ryml-bm-emit-mid-config-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-mid-config: CPU time](./ryml-bm-emit-mid-config-all-cpu_time_ms.png)](./ryml-bm-emit-mid-config-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                  emit benchmark: mid-config                                                 |
+----------------------------------+--------------+--------------+----------------+---------------+-------------+-------------+
| function                         |         MB/s |      MB/s(x) |        MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+--------------+--------------+----------------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |       650.09 |       76.96x |       7596.07% |          0.98 |       0.01x |     -98.70% |
| ryml_yaml_ievt_str               |       678.21 |       80.29x |       7929.00% |          0.94 |       0.01x |     -98.75% |
| ryml_yaml_ievt_ostream           |       408.96 |       48.42x |       4741.51% |          1.56 |       0.02x |     -97.93% |
| ryml_yaml_ievt_ofstream          |       369.23 |       43.71x |       4271.12% |          1.73 |       0.02x |     -97.71% |
| ryml_yaml_ievt_file              |       421.22 |       49.87x |       4886.63% |          1.52 |       0.02x |     -97.99% |
| ryml_yaml_ievt_str_file          |       653.75 |       77.39x |       7639.42% |          0.98 |       0.01x |     -98.71% |
| ryml_yaml_tree_str_reserve       |       674.18 |       79.81x |       7881.26% |          0.95 |       0.01x |     -98.75% |
| ryml_yaml_tree_str               |       687.17 |       81.35x |       8035.09% |          0.93 |       0.01x |     -98.77% |
| ryml_yaml_tree_ostream           |       435.44 |       51.55x |       5055.00% |          1.47 |       0.02x |     -98.06% |
| ryml_yaml_tree_ofstream          |       396.44 |       46.93x |       4593.27% |          1.61 |       0.02x |     -97.87% |
| ryml_yaml_tree_file              |       466.51 |       55.23x |       5422.78% |          1.37 |       0.02x |     -98.19% |
| ryml_yaml_tree_str_file          |       653.61 |       77.38x |       7637.78% |          0.98 |       0.01x |     -98.71% |
| ryml_yaml_ievt_nosty_str_reserve |       650.72 |       77.04x |       7603.59% |          0.98 |       0.01x |     -98.70% |
| ryml_yaml_ievt_nosty_str         |       367.65 |       43.52x |       4252.39% |          1.74 |       0.02x |     -97.70% |
| ryml_yaml_ievt_nosty_ostream     |       298.43 |       35.33x |       3432.92% |          2.14 |       0.03x |     -97.17% |
| ryml_yaml_ievt_nosty_ofstream    |       278.89 |       33.02x |       3201.63% |          2.29 |       0.03x |     -96.97% |
| ryml_yaml_ievt_nosty_file        |       286.90 |       33.97x |       3296.50% |          2.23 |       0.03x |     -97.06% |
| ryml_yaml_ievt_nosty_str_file    |       358.13 |       42.40x |       4139.71% |          1.78 |       0.02x |     -97.64% |
| ryml_yaml_tree_nosty_str_reserve |       675.00 |       79.91x |       7891.05% |          0.95 |       0.01x |     -98.75% |
| ryml_yaml_tree_nosty_str         |       373.90 |       44.26x |       4326.47% |          1.71 |       0.02x |     -97.74% |
| ryml_yaml_tree_nosty_ostream     |       298.81 |       35.37x |       3437.45% |          2.14 |       0.03x |     -97.17% |
| ryml_yaml_tree_nosty_ofstream    |       285.71 |       33.82x |       3282.35% |          2.24 |       0.03x |     -97.04% |
| ryml_yaml_tree_nosty_file        |       303.06 |       35.88x |       3487.74% |          2.11 |       0.03x |     -97.21% |
| ryml_yaml_tree_nosty_str_file    |       359.75 |       42.59x |       4158.91% |          1.78 |       0.02x |     -97.65% |
| fyaml_str_reserve                | 226622114.03 | 26828695.22x | 2682869422.19% |          0.00 |       0.00x |    -100.00% |
| fyaml_str                        | 228160882.31 | 27010862.55x | 2701086155.06% |          0.00 |       0.00x |    -100.00% |
| fyaml_ostream                    |  34349806.88 |  4066507.38x |  406650638.28% |          0.00 |       0.00x |    -100.00% |
| yamlcpp_                         |         8.45 |        1.00x |          0.00% |         75.68 |       1.00x |       0.00% |
+----------------------------------+--------------+--------------+----------------+---------------+-------------+-------------+
```


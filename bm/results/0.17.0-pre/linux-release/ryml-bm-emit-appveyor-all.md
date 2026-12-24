## emit benchmark: appveyor

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-appveyor-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-appveyor-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: appveyor

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-appveyor-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-appveyor-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-appveyor: MB/s](./ryml-bm-emit-appveyor-all-mega_bytes_per_second.png)](./ryml-bm-emit-appveyor-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-appveyor: CPU time](./ryml-bm-emit-appveyor-all-cpu_time_ms.png)](./ryml-bm-emit-appveyor-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                           emit benchmark: appveyor                                          |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  941.18 |  81.67x | 8066.84% |          0.00 |       0.01x |     -98.78% |
| ryml_yaml_ievt_str               |  938.57 |  81.44x | 8044.20% |          0.00 |       0.01x |     -98.77% |
| ryml_yaml_ievt_ostream           |  492.51 |  42.74x | 4173.64% |          0.00 |       0.02x |     -97.66% |
| ryml_yaml_ievt_ofstream          |  414.50 |  35.97x | 3496.69% |          0.01 |       0.03x |     -97.22% |
| ryml_yaml_ievt_file              |  491.23 |  42.62x | 4162.47% |          0.00 |       0.02x |     -97.65% |
| ryml_yaml_ievt_str_file          |  763.93 |  66.29x | 6528.84% |          0.00 |       0.02x |     -98.49% |
| ryml_yaml_tree_str_reserve       | 1045.64 |  90.73x | 8973.29% |          0.00 |       0.01x |     -98.90% |
| ryml_yaml_tree_str               | 1059.95 |  91.97x | 9097.42% |          0.00 |       0.01x |     -98.91% |
| ryml_yaml_tree_ostream           |  504.09 |  43.74x | 4274.10% |          0.00 |       0.02x |     -97.71% |
| ryml_yaml_tree_ofstream          |  443.93 |  38.52x | 3752.11% |          0.00 |       0.03x |     -97.40% |
| ryml_yaml_tree_file              |  534.48 |  46.38x | 4537.82% |          0.00 |       0.02x |     -97.84% |
| ryml_yaml_tree_str_file          |  826.21 |  71.69x | 7069.18% |          0.00 |       0.01x |     -98.61% |
| ryml_yaml_ievt_nosty_str_reserve |  939.49 |  81.52x | 8052.15% |          0.00 |       0.01x |     -98.77% |
| ryml_yaml_ievt_nosty_str         |  598.59 |  51.94x | 5094.09% |          0.00 |       0.02x |     -98.07% |
| ryml_yaml_ievt_nosty_ostream     |  382.75 |  33.21x | 3221.22% |          0.01 |       0.03x |     -96.99% |
| ryml_yaml_ievt_nosty_ofstream    |  331.17 |  28.74x | 2773.67% |          0.01 |       0.03x |     -96.52% |
| ryml_yaml_ievt_nosty_file        |  362.20 |  31.43x | 3042.88% |          0.01 |       0.03x |     -96.82% |
| ryml_yaml_ievt_nosty_str_file    |  517.54 |  44.91x | 4390.82% |          0.00 |       0.02x |     -97.77% |
| ryml_yaml_tree_nosty_str_reserve | 1043.98 |  90.59x | 8958.84% |          0.00 |       0.01x |     -98.90% |
| ryml_yaml_tree_nosty_str         |  667.67 |  57.94x | 5693.54% |          0.00 |       0.02x |     -98.27% |
| ryml_yaml_tree_nosty_ostream     |  381.27 |  33.08x | 3208.38% |          0.01 |       0.03x |     -96.98% |
| ryml_yaml_tree_nosty_ofstream    |  336.37 |  29.19x | 2818.75% |          0.01 |       0.03x |     -96.57% |
| ryml_yaml_tree_nosty_file        |  387.40 |  33.62x | 3261.59% |          0.01 |       0.03x |     -97.03% |
| ryml_yaml_tree_nosty_str_file    |  570.60 |  49.51x | 4851.25% |          0.00 |       0.02x |     -97.98% |
| fyaml_str_reserve                |   80.01 |   6.94x |  594.28% |          0.03 |       0.14x |     -85.60% |
| fyaml_str                        |   80.05 |   6.95x |  594.59% |          0.03 |       0.14x |     -85.60% |
| fyaml_ostream                    |   74.08 |   6.43x |  542.77% |          0.03 |       0.16x |     -84.44% |
| yamlcpp_                         |   11.52 |   1.00x |    0.00% |          0.18 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```


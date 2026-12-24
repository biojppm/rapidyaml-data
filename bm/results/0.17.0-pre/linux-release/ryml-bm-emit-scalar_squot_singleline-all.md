## emit benchmark: scalar_squot_singleline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-scalar_squot_singleline-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-scalar_squot_singleline-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: scalar_squot_singleline

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-scalar_squot_singleline-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-scalar_squot_singleline-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_squot_singleline: MB/s](./ryml-bm-emit-scalar_squot_singleline-all-mega_bytes_per_second.png)](./ryml-bm-emit-scalar_squot_singleline-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_squot_singleline: CPU time](./ryml-bm-emit-scalar_squot_singleline-all-cpu_time_ms.png)](./ryml-bm-emit-scalar_squot_singleline-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                   emit benchmark: scalar_squot_singleline                                    |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1049.23 | 114.52x | 11351.71% |          0.00 |       0.01x |     -99.13% |
| ryml_yaml_ievt_str               | 1066.84 | 116.44x | 11543.92% |          0.00 |       0.01x |     -99.14% |
| ryml_yaml_ievt_ostream           |  607.20 |  66.27x |  6527.18% |          0.01 |       0.02x |     -98.49% |
| ryml_yaml_ievt_ofstream          |  533.48 |  58.23x |  5722.60% |          0.01 |       0.02x |     -98.28% |
| ryml_yaml_ievt_file              |  577.67 |  63.05x |  6204.88% |          0.01 |       0.02x |     -98.41% |
| ryml_yaml_ievt_str_file          |  878.50 |  95.88x |  9488.34% |          0.01 |       0.01x |     -98.96% |
| ryml_yaml_tree_str_reserve       |  948.80 | 103.56x | 10255.58% |          0.01 |       0.01x |     -99.03% |
| ryml_yaml_tree_str               |  957.73 | 104.53x | 10353.06% |          0.01 |       0.01x |     -99.04% |
| ryml_yaml_tree_ostream           |  725.60 |  79.19x |  7819.46% |          0.01 |       0.01x |     -98.74% |
| ryml_yaml_tree_ofstream          |  617.82 |  67.43x |  6643.15% |          0.01 |       0.01x |     -98.52% |
| ryml_yaml_tree_file              |  685.66 |  74.84x |  7383.60% |          0.01 |       0.01x |     -98.66% |
| ryml_yaml_tree_str_file          |  815.77 |  89.04x |  8803.61% |          0.01 |       0.01x |     -98.88% |
| ryml_yaml_ievt_nosty_str_reserve | 1049.86 | 114.59x | 11358.56% |          0.00 |       0.01x |     -99.13% |
| ryml_yaml_ievt_nosty_str         |  639.22 |  69.77x |  6876.70% |          0.01 |       0.01x |     -98.57% |
| ryml_yaml_ievt_nosty_ostream     |  521.79 |  56.95x |  5595.07% |          0.01 |       0.02x |     -98.24% |
| ryml_yaml_ievt_nosty_ofstream    |  466.16 |  50.88x |  4987.89% |          0.01 |       0.02x |     -98.03% |
| ryml_yaml_ievt_nosty_file        |  455.25 |  49.69x |  4868.78% |          0.01 |       0.02x |     -97.99% |
| ryml_yaml_ievt_nosty_str_file    |  567.41 |  61.93x |  6093.00% |          0.01 |       0.02x |     -98.39% |
| ryml_yaml_tree_nosty_str_reserve |  951.83 | 103.89x | 10288.66% |          0.01 |       0.01x |     -99.04% |
| ryml_yaml_tree_nosty_str         |  723.88 |  79.01x |  7800.74% |          0.01 |       0.01x |     -98.73% |
| ryml_yaml_tree_nosty_ostream     |  552.83 |  60.34x |  5933.80% |          0.01 |       0.02x |     -98.34% |
| ryml_yaml_tree_nosty_ofstream    |  491.24 |  53.62x |  5261.57% |          0.01 |       0.02x |     -98.13% |
| ryml_yaml_tree_nosty_file        |  511.71 |  55.85x |  5485.01% |          0.01 |       0.02x |     -98.21% |
| ryml_yaml_tree_nosty_str_file    |  638.71 |  69.71x |  6871.18% |          0.01 |       0.01x |     -98.57% |
| fyaml_str_reserve                |  175.39 |  19.14x |  1814.30% |          0.03 |       0.05x |     -94.78% |
| fyaml_str                        |  175.24 |  19.13x |  1812.61% |          0.03 |       0.05x |     -94.77% |
| fyaml_ostream                    |  158.17 |  17.26x |  1626.32% |          0.03 |       0.06x |     -94.21% |
| yamlcpp_                         |    9.16 |   1.00x |     0.00% |          0.53 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```


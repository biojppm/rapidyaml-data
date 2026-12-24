## emit benchmark: scalar_dquot_singleline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-scalar_dquot_singleline-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-scalar_dquot_singleline-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: scalar_dquot_singleline

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-scalar_dquot_singleline-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-scalar_dquot_singleline-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_dquot_singleline: MB/s](./ryml-bm-emit-scalar_dquot_singleline-all-mega_bytes_per_second.png)](./ryml-bm-emit-scalar_dquot_singleline-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_dquot_singleline: CPU time](./ryml-bm-emit-scalar_dquot_singleline-all-cpu_time_ms.png)](./ryml-bm-emit-scalar_dquot_singleline-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                   emit benchmark: scalar_dquot_singleline                                   |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  643.47 |  70.77x | 6976.77% |          0.01 |       0.01x |     -98.59% |
| ryml_yaml_ievt_str               |  648.71 |  71.34x | 7034.40% |          0.01 |       0.01x |     -98.60% |
| ryml_yaml_ievt_ostream           |  474.01 |  52.13x | 5113.09% |          0.01 |       0.02x |     -98.08% |
| ryml_yaml_ievt_ofstream          |  432.77 |  47.60x | 4659.56% |          0.01 |       0.02x |     -97.90% |
| ryml_yaml_ievt_file              |  462.39 |  50.85x | 4985.29% |          0.01 |       0.02x |     -98.03% |
| ryml_yaml_ievt_str_file          |  576.90 |  63.45x | 6244.66% |          0.01 |       0.02x |     -98.42% |
| ryml_yaml_tree_str_reserve       |  738.82 |  81.25x | 8025.40% |          0.01 |       0.01x |     -98.77% |
| ryml_yaml_tree_str               |  738.95 |  81.27x | 8026.90% |          0.01 |       0.01x |     -98.77% |
| ryml_yaml_tree_ostream           |  538.04 |  59.17x | 5817.29% |          0.01 |       0.02x |     -98.31% |
| ryml_yaml_tree_ofstream          |  482.10 |  53.02x | 5202.08% |          0.01 |       0.02x |     -98.11% |
| ryml_yaml_tree_file              |  482.84 |  53.10x | 5210.23% |          0.01 |       0.02x |     -98.12% |
| ryml_yaml_tree_str_file          |  651.97 |  71.70x | 7070.26% |          0.01 |       0.01x |     -98.61% |
| ryml_yaml_ievt_nosty_str_reserve |  643.69 |  70.79x | 6979.17% |          0.01 |       0.01x |     -98.59% |
| ryml_yaml_ievt_nosty_str         |  631.07 |  69.40x | 6840.37% |          0.01 |       0.01x |     -98.56% |
| ryml_yaml_ievt_nosty_ostream     |  513.22 |  56.44x | 5544.36% |          0.01 |       0.02x |     -98.23% |
| ryml_yaml_ievt_nosty_ofstream    |  460.99 |  50.70x | 4969.88% |          0.01 |       0.02x |     -98.03% |
| ryml_yaml_ievt_nosty_file        |  451.18 |  49.62x | 4862.02% |          0.01 |       0.02x |     -97.98% |
| ryml_yaml_ievt_nosty_str_file    |  561.51 |  61.75x | 6075.45% |          0.01 |       0.02x |     -98.38% |
| ryml_yaml_tree_nosty_str_reserve |  740.25 |  81.41x | 8041.10% |          0.01 |       0.01x |     -98.77% |
| ryml_yaml_tree_nosty_str         |  718.82 |  79.05x | 7805.49% |          0.01 |       0.01x |     -98.74% |
| ryml_yaml_tree_nosty_ostream     |  543.99 |  59.83x | 5882.70% |          0.01 |       0.02x |     -98.33% |
| ryml_yaml_tree_nosty_ofstream    |  487.02 |  53.56x | 5256.17% |          0.01 |       0.02x |     -98.13% |
| ryml_yaml_tree_nosty_file        |  506.98 |  55.76x | 5475.67% |          0.01 |       0.02x |     -98.21% |
| ryml_yaml_tree_nosty_str_file    |  633.97 |  69.72x | 6872.28% |          0.01 |       0.01x |     -98.57% |
| fyaml_str_reserve                |  196.78 |  21.64x | 2064.11% |          0.02 |       0.05x |     -95.38% |
| fyaml_str                        |  196.69 |  21.63x | 2063.18% |          0.02 |       0.05x |     -95.38% |
| fyaml_ostream                    |  175.59 |  19.31x | 1831.13% |          0.03 |       0.05x |     -94.82% |
| yamlcpp_                         |    9.09 |   1.00x |    0.00% |          0.53 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```


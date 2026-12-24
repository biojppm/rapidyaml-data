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
  * [MB/s](./ryml-bm-emit-scalar_squot_singleline-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-scalar_squot_singleline-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_squot_singleline: MB/s](./ryml-bm-emit-scalar_squot_singleline-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-scalar_squot_singleline-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_squot_singleline: CPU time](./ryml-bm-emit-scalar_squot_singleline-cmp-cpu_time_ms.png)](./ryml-bm-emit-scalar_squot_singleline-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                            emit benchmark: scalar_squot_singleline                            |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1049.23 | 114.52x | 11351.71% |          0.00 |       0.01x |     -99.13% |
| ryml.tree         |  948.80 | 103.56x | 10255.58% |          0.01 |       0.01x |     -99.03% |
| fyaml_str_reserve |  175.39 |  19.14x |  1814.30% |          0.03 |       0.05x |     -94.78% |
| fyaml_str         |  175.24 |  19.13x |  1812.61% |          0.03 |       0.05x |     -94.77% |
| fyaml_ostream     |  158.17 |  17.26x |  1626.32% |          0.03 |       0.06x |     -94.21% |
| yamlcpp_          |    9.16 |   1.00x |     0.00% |          0.53 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```


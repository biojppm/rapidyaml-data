## emit benchmark: scalar_squot_multiline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-scalar_squot_multiline-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-scalar_squot_multiline-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: scalar_squot_multiline

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-scalar_squot_multiline-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-scalar_squot_multiline-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_squot_multiline: MB/s](./ryml-bm-emit-scalar_squot_multiline-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-scalar_squot_multiline-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_squot_multiline: CPU time](./ryml-bm-emit-scalar_squot_multiline-cmp-cpu_time_ms.png)](./ryml-bm-emit-scalar_squot_multiline-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                             emit benchmark: scalar_squot_multiline                            |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1822.50 | 203.10x | 20210.06% |          0.04 |       0.00x |     -99.51% |
| ryml.tree         | 1359.49 | 151.50x | 15050.30% |          0.05 |       0.01x |     -99.34% |
| fyaml_str_reserve |   50.65 |   5.64x |   464.47% |          1.43 |       0.18x |     -82.28% |
| fyaml_str         |   50.89 |   5.67x |   467.17% |          1.42 |       0.18x |     -82.37% |
| fyaml_ostream     |   50.64 |   5.64x |   464.39% |          1.43 |       0.18x |     -82.28% |
| yamlcpp_          |    8.97 |   1.00x |     0.00% |          8.05 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```


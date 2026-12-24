## emit benchmark: syn-noesc

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-syn-noesc-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-syn-noesc-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: syn-noesc

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-syn-noesc-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-syn-noesc-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-syn-noesc: MB/s](./ryml-bm-emit-syn-noesc-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-syn-noesc-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-syn-noesc: CPU time](./ryml-bm-emit-syn-noesc-cmp-cpu_time_ms.png)](./ryml-bm-emit-syn-noesc-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                  emit benchmark: syn-noesc                                   |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  676.90 |  84.93x | 8392.92% |          1.40 |       0.01x |     -98.82% |
| ryml.tree         |  616.97 |  77.41x | 7641.04% |          1.54 |       0.01x |     -98.71% |
| fyaml_str_reserve |  343.93 |  43.15x | 4215.28% |          2.76 |       0.02x |     -97.68% |
| fyaml_str         |  343.96 |  43.16x | 4215.56% |          2.76 |       0.02x |     -97.68% |
| fyaml_ostream     |  301.34 |  37.81x | 3680.87% |          3.15 |       0.03x |     -97.36% |
| yamlcpp_          |    7.97 |   1.00x |    0.00% |        119.21 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```


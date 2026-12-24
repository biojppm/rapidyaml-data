## emit benchmark: syn-c0

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-syn-c0-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-syn-c0-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: syn-c0

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-syn-c0-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-syn-c0-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-syn-c0: MB/s](./ryml-bm-emit-syn-c0-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-syn-c0-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-syn-c0: CPU time](./ryml-bm-emit-syn-c0-cmp-cpu_time_ms.png)](./ryml-bm-emit-syn-c0-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                    emit benchmark: syn-c0                                    |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  423.12 |  23.87x | 2287.09% |          2.25 |       0.04x |     -95.81% |
| ryml.tree         |  440.63 |  24.86x | 2385.84% |          2.16 |       0.04x |     -95.98% |
| fyaml_str_reserve |   36.57 |   2.06x |  106.33% |         25.98 |       0.48x |     -51.53% |
| fyaml_str         |   35.83 |   2.02x |  102.15% |         26.51 |       0.49x |     -50.53% |
| fyaml_ostream     |   35.43 |   2.00x |   99.86% |         26.82 |       0.50x |     -49.97% |
| yamlcpp_          |   17.73 |   1.00x |    0.00% |         53.60 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```


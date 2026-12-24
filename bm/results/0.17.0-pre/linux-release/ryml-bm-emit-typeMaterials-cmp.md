## emit benchmark: typeMaterials

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-typeMaterials-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-typeMaterials-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: typeMaterials

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-typeMaterials-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-typeMaterials-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-typeMaterials: MB/s](./ryml-bm-emit-typeMaterials-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-typeMaterials-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-typeMaterials: CPU time](./ryml-bm-emit-typeMaterials-cmp-cpu_time_ms.png)](./ryml-bm-emit-typeMaterials-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                emit benchmark: typeMaterials                                 |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  490.98 |  71.79x | 7079.08% |          4.08 |       0.01x |     -98.61% |
| ryml.tree         |  508.11 |  74.30x | 7329.53% |          3.94 |       0.01x |     -98.65% |
| fyaml_str_reserve |   43.99 |   6.43x |  543.19% |         45.50 |       0.16x |     -84.45% |
| fyaml_str         |   43.51 |   6.36x |  536.27% |         46.00 |       0.16x |     -84.28% |
| fyaml_ostream     |   40.06 |   5.86x |  485.73% |         49.97 |       0.17x |     -82.93% |
| yamlcpp_          |    6.84 |   1.00x |    0.00% |        292.67 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```


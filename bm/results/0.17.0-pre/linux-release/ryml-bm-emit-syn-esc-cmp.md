## emit benchmark: syn-esc

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-syn-esc-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-syn-esc-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: syn-esc

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-syn-esc-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-syn-esc-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-syn-esc: MB/s](./ryml-bm-emit-syn-esc-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-syn-esc-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-syn-esc: CPU time](./ryml-bm-emit-syn-esc-cmp-cpu_time_ms.png)](./ryml-bm-emit-syn-esc-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                   emit benchmark: syn-esc                                    |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  512.35 |  31.96x | 3095.64% |          1.87 |       0.03x |     -96.87% |
| ryml.tree         |  505.68 |  31.54x | 3054.06% |          1.90 |       0.03x |     -96.83% |
| fyaml_str_reserve |   37.88 |   2.36x |  136.24% |         25.32 |       0.42x |     -57.67% |
| fyaml_str         |   38.00 |   2.37x |  136.99% |         25.24 |       0.42x |     -57.80% |
| fyaml_ostream     |   36.69 |   2.29x |  128.84% |         26.14 |       0.44x |     -56.30% |
| yamlcpp_          |   16.03 |   1.00x |    0.00% |         59.81 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```


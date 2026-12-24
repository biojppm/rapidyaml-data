## emit benchmark: mid-text

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-mid-text-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-mid-text-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: mid-text

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-mid-text-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-mid-text-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-mid-text: MB/s](./ryml-bm-emit-mid-text-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-mid-text-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-mid-text: CPU time](./ryml-bm-emit-mid-text-cmp-cpu_time_ms.png)](./ryml-bm-emit-mid-text-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                    emit benchmark: mid-text                                   |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         |  670.51 |  90.75x |  8974.74% |          0.95 |       0.01x |     -98.90% |
| ryml.tree         |  800.17 | 108.29x | 10729.48% |          0.80 |       0.01x |     -99.08% |
| fyaml_str_reserve |   41.70 |   5.64x |   464.38% |         15.33 |       0.18x |     -82.28% |
| fyaml_str         |   41.32 |   5.59x |   459.29% |         15.47 |       0.18x |     -82.12% |
| fyaml_ostream     |   40.07 |   5.42x |   442.32% |         15.95 |       0.18x |     -81.56% |
| yamlcpp_          |    7.39 |   1.00x |     0.00% |         86.52 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```


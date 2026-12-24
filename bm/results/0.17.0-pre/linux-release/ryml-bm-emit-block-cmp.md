## emit benchmark: block

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-block-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-block-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: block

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-block-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-block-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-block: MB/s](./ryml-bm-emit-block-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-block-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-block: CPU time](./ryml-bm-emit-block-cmp-cpu_time_ms.png)](./ryml-bm-emit-block-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                    emit benchmark: block                                     |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         | 1270.28 |  92.90x | 9190.10% |         64.30 |       0.01x |     -98.92% |
| ryml.tree         | 1076.66 |  78.74x | 7774.12% |         75.87 |       0.01x |     -98.73% |
| fyaml_str_reserve |   33.36 |   2.44x |  144.00% |       2448.29 |       0.41x |     -59.02% |
| fyaml_str         |   33.44 |   2.45x |  144.53% |       2443.00 |       0.41x |     -59.10% |
| fyaml_ostream     |   31.67 |   2.32x |  131.60% |       2579.33 |       0.43x |     -56.82% |
| yamlcpp_          |   13.67 |   1.00x |    0.00% |       5973.81 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```


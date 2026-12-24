## emit benchmark: typeDogma

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-typeDogma-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-typeDogma-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: typeDogma

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-typeDogma-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-typeDogma-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-typeDogma: MB/s](./ryml-bm-emit-typeDogma-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-typeDogma-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-typeDogma: CPU time](./ryml-bm-emit-typeDogma-cmp-cpu_time_ms.png)](./ryml-bm-emit-typeDogma-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                  emit benchmark: typeDogma                                   |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  464.59 |  73.20x | 7220.02% |         46.30 |       0.01x |     -98.63% |
| ryml.tree         |  454.74 |  71.65x | 7064.88% |         47.30 |       0.01x |     -98.60% |
| fyaml_str_reserve |   20.41 |   3.22x |  221.61% |       1053.74 |       0.31x |     -68.91% |
| fyaml_str         |   20.36 |   3.21x |  220.85% |       1056.26 |       0.31x |     -68.83% |
| fyaml_ostream     |   19.52 |   3.08x |  207.54% |       1101.99 |       0.33x |     -67.48% |
| yamlcpp_          |    6.35 |   1.00x |    0.00% |       3388.99 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

